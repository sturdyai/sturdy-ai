#!/usr/bin/env node
/**
 * validate-base.mjs — Obsidian Bases (.base) structural + reference validator.
 *
 * Usage:
 *   node validate-base.mjs <file>.base
 *
 * Checks (no deps — hand-rolled parser for the YAML subset Bases files use):
 *   1. File parses as YAML (fails clearly, with a line number, if not)
 *   2. Every `formula.X` reference anywhere in the file resolves to a
 *      defined entry under top-level `formulas:`
 *   3. Every plain property reference used in a view's `order`,
 *      `groupBy.property` or `summaries` keys, or declared under top-level
 *      `properties:`, is flagged if it doesn't appear anywhere else in the
 *      file's own schema (a lone reference is often a typo — since property
 *      names live in vault note frontmatter, not in the .base file itself,
 *      this is a heuristic NOTE, not a hard failure)
 *
 * The parser supports block mappings, block sequences (including inline
 * `- key: value` items), and quoted/plain/number/bool/null scalars — the
 * subset the Bases schema (see ../SKILL.md) actually uses. It does NOT
 * support flow collections (`[..]`/`{..}`), block scalars (`|`/`>`),
 * anchors/aliases, or tab indentation — none of which appear in a Bases
 * file, per the schema this skill authors.
 *
 * Exits 0 on pass (formula.X references all resolve — property NOTEs alone
 * don't fail the build), 1 on a YAML parse failure or an unresolved
 * formula.X reference.
 */

import { readFileSync } from "node:fs";

class ParseError extends Error {
  constructor(lineNo, message) {
    super(message);
    this.lineNo = lineNo;
  }
}

// --- comment stripping (quote-aware) ---------------------------------

function stripComment(rawLine) {
  let inSingle = false;
  let inDouble = false;
  for (let i = 0; i < rawLine.length; i++) {
    const c = rawLine[i];
    if (inSingle) {
      if (c === "'") {
        if (rawLine[i + 1] === "'") {
          i++;
          continue;
        }
        inSingle = false;
      }
      continue;
    }
    if (inDouble) {
      if (c === "\\") {
        i++;
        continue;
      }
      if (c === '"') inDouble = false;
      continue;
    }
    if (c === "'") {
      inSingle = true;
      continue;
    }
    if (c === '"') {
      inDouble = true;
      continue;
    }
    if (c === "#" && (i === 0 || /\s/.test(rawLine[i - 1]))) {
      return rawLine.slice(0, i);
    }
  }
  return rawLine;
}

// --- mapping-colon detection (quote-aware; colon must be followed by
//     whitespace or end-of-line to count as a "key:" separator) --------

function findMappingColon(text) {
  let inSingle = false;
  let inDouble = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (inSingle) {
      if (c === "'") {
        if (text[i + 1] === "'") {
          i++;
          continue;
        }
        inSingle = false;
      }
      continue;
    }
    if (inDouble) {
      if (c === "\\") {
        i++;
        continue;
      }
      if (c === '"') inDouble = false;
      continue;
    }
    if (c === "'") {
      inSingle = true;
      continue;
    }
    if (c === '"') {
      inDouble = true;
      continue;
    }
    if (c === ":") {
      const next = text[i + 1];
      if (next === undefined || next === " " || next === "\t") return i;
    }
  }
  return -1;
}

function isMappingLine(text) {
  return findMappingColon(text) !== -1;
}

// Parses a scalar, actually walking quoted strings char-by-char (rather
// than just checking first/last char) so a malformed quote — e.g. the
// classic `"if(done, "Yes", "No")"` double-quotes-inside-double-quotes
// mistake called out in ../SKILL.md's Troubleshooting section — fails
// clearly instead of being silently swallowed.
function parseScalar(text, lineNo) {
  if (text === "") return null;

  if (text[0] === "'") {
    let i = 1;
    let result = "";
    let closed = false;
    while (i < text.length) {
      if (text[i] === "'") {
        if (text[i + 1] === "'") {
          result += "'";
          i += 2;
          continue;
        }
        closed = true;
        i++;
        break;
      }
      result += text[i];
      i++;
    }
    if (!closed) throw new ParseError(lineNo, `unterminated single-quoted scalar: ${text}`);
    const rest = text.slice(i).trim();
    if (rest !== "") throw new ParseError(lineNo, `unexpected content after closing quote: "${rest}"`);
    return result;
  }

  if (text[0] === '"') {
    let i = 1;
    let result = "";
    let closed = false;
    while (i < text.length) {
      const c = text[i];
      if (c === "\\") {
        const next = text[i + 1];
        switch (next) {
          case "n":
            result += "\n";
            break;
          case "t":
            result += "\t";
            break;
          case '"':
            result += '"';
            break;
          case "\\":
            result += "\\";
            break;
          default:
            result += next === undefined ? "" : next;
        }
        i += 2;
        continue;
      }
      if (c === '"') {
        closed = true;
        i++;
        break;
      }
      result += c;
      i++;
    }
    if (!closed) throw new ParseError(lineNo, `unterminated double-quoted scalar: ${text}`);
    const rest = text.slice(i).trim();
    if (rest !== "") {
      throw new ParseError(lineNo, `unexpected content after closing quote (unescaped " inside a double-quoted string?): "${rest}"`);
    }
    return result;
  }

  if (/^(null|Null|NULL|~)$/.test(text)) return null;
  if (/^(true|True|TRUE)$/.test(text)) return true;
  if (/^(false|False|FALSE)$/.test(text)) return false;
  if (/^-?\d+$/.test(text)) return parseInt(text, 10);
  if (/^-?\d+\.\d+$/.test(text)) return parseFloat(text);
  return text;
}

// --- line preprocessing: strip comments, detect indentation and
//     sequence-dash prefixes, drop blank lines ------------------------

function preprocess(rawLines) {
  const lines = [];
  for (let i = 0; i < rawLines.length; i++) {
    const lineNo = i + 1;
    const stripped = stripComment(rawLines[i]);
    const leading = stripped.match(/^[ \t]*/)[0];
    if (leading.includes("\t")) {
      throw new ParseError(lineNo, "indentation must use spaces, not tabs");
    }
    const indent = leading.length;
    const content = stripped.slice(indent).replace(/\s+$/, "");
    if (content === "") continue;

    let seqIndent = null;
    let contentIndent = indent;
    let text = content;

    if (content === "-") {
      seqIndent = indent;
      contentIndent = indent + 1;
      text = "";
    } else {
      const m = content.match(/^-(\s+)(.*)$/);
      if (m) {
        seqIndent = indent;
        contentIndent = indent + 1 + m[1].length;
        text = m[2];
      }
    }

    lines.push({ lineNo, indent: contentIndent, seqIndent, text });
  }
  return lines;
}

// --- recursive-descent block parser -----------------------------------

function parseAtIndent(lines, pos, indent) {
  if (pos >= lines.length) return [null, pos];
  const entry = lines[pos];
  if (entry.seqIndent === indent) return parseSequence(lines, pos, indent);
  if (entry.indent === indent) {
    if (isMappingLine(entry.text)) return parseMapping(lines, pos, indent);
    return [parseScalar(entry.text, entry.lineNo), pos + 1];
  }
  return [null, pos];
}

function parseSequence(lines, pos, indent) {
  const arr = [];
  while (pos < lines.length && lines[pos].seqIndent === indent) {
    const entry = lines[pos];
    if (entry.text === "") {
      pos++;
      if (pos < lines.length) {
        const next = lines[pos];
        const nextEff = next.seqIndent !== null ? next.seqIndent : next.indent;
        if (nextEff > indent) {
          const [val, newPos] = parseAtIndent(lines, pos, nextEff);
          arr.push(val);
          pos = newPos;
          continue;
        }
      }
      arr.push(null);
    } else if (isMappingLine(entry.text)) {
      const [val, newPos] = parseMapping(lines, pos, entry.indent);
      arr.push(val);
      pos = newPos;
    } else {
      arr.push(parseScalar(entry.text, entry.lineNo));
      pos++;
    }
  }
  return [arr, pos];
}

function parseMapping(lines, pos, indent) {
  const obj = {};
  let first = true;
  while (pos < lines.length) {
    const entry = lines[pos];
    if (entry.indent !== indent) break;
    if (!first && entry.seqIndent !== null) break; // sibling sequence item, not a continuation key
    first = false;

    if (!isMappingLine(entry.text)) {
      throw new ParseError(entry.lineNo, `expected "key: value" but found "${entry.text}"`);
    }
    const idx = findMappingColon(entry.text);
    const key = parseScalar(entry.text.slice(0, idx).trim(), entry.lineNo);
    const valueText = entry.text.slice(idx + 1).trim();

    if (valueText === "") {
      pos++;
      if (pos < lines.length) {
        const next = lines[pos];
        const nextEff = next.seqIndent !== null ? next.seqIndent : next.indent;
        if (nextEff > indent) {
          const [val, newPos] = parseAtIndent(lines, pos, nextEff);
          obj[key] = val;
          pos = newPos;
          continue;
        }
      }
      obj[key] = null;
    } else {
      obj[key] = parseScalar(valueText, entry.lineNo);
      pos++;
    }
  }
  return [obj, pos];
}

function parseDocument(lines) {
  if (lines.length === 0) return {};
  if (lines[0].indent !== 0) {
    throw new ParseError(lines[0].lineNo, `top-level content must start at column 0 (found indentation ${lines[0].indent})`);
  }
  const [val, endPos] = parseAtIndent(lines, 0, 0);
  if (endPos !== lines.length) {
    const stray = lines[endPos];
    throw new ParseError(stray.lineNo, `unexpected indentation (${stray.indent}) — check alignment of "${stray.text}"`);
  }
  if (val === null) return {};
  if (typeof val !== "object" || Array.isArray(val)) {
    throw new ParseError(lines[0].lineNo, "top level of a .base file must be a mapping (filters/formulas/properties/summaries/views)");
  }
  return val;
}

// --- semantic checks ----------------------------------------------------

function normalizeProp(name) {
  return typeof name === "string" && name.startsWith("note.") ? name.slice(5) : name;
}

function isBuiltin(name) {
  return typeof name === "string" && (name.startsWith("file.") || name.startsWith("formula."));
}

function main() {
  const filePath = process.argv[2];
  if (!filePath) {
    console.error("Usage: node validate-base.mjs <file>.base");
    process.exit(1);
  }

  let raw;
  try {
    raw = readFileSync(filePath, "utf8");
  } catch (err) {
    console.error(`FAIL: could not read file "${filePath}": ${err.message}`);
    process.exit(1);
  }

  let lines, doc;
  try {
    lines = preprocess(raw.split(/\r?\n/));
    doc = parseDocument(lines);
  } catch (err) {
    if (err instanceof ParseError) {
      console.error(`FAIL: "${filePath}" is not valid YAML — line ${err.lineNo}: ${err.message}`);
    } else {
      console.error(`FAIL: "${filePath}" is not valid YAML — ${err.message}`);
    }
    process.exit(1);
  }

  const formulas = doc.formulas && typeof doc.formulas === "object" && !Array.isArray(doc.formulas) ? doc.formulas : {};
  const properties = doc.properties && typeof doc.properties === "object" && !Array.isArray(doc.properties) ? doc.properties : {};
  const views = Array.isArray(doc.views) ? doc.views : [];
  const formulaNames = new Set(Object.keys(formulas));

  // --- formula.X reference resolution: scan every line's content (this
  //     covers filters, formulas, order, groupBy, summaries and
  //     properties across every view, since formula.X can appear inside
  //     any of them) for `formula.<name>` tokens ---
  const FORMULA_REF_RE = /\bformula\.([A-Za-z_][A-Za-z0-9_]*)/g;
  const seen = new Set();
  const formulaRefs = [];
  for (const entry of lines) {
    let m;
    FORMULA_REF_RE.lastIndex = 0;
    while ((m = FORMULA_REF_RE.exec(entry.text))) {
      const key = `${m[1]}@${entry.lineNo}`;
      if (seen.has(key)) continue;
      seen.add(key);
      formulaRefs.push({ name: m[1], lineNo: entry.lineNo });
    }
  }
  const unresolved = formulaRefs.filter((r) => !formulaNames.has(r.name));

  // --- orphan property references: order / groupBy.property / summaries
  //     keys per view, plus top-level `properties:` declarations ---
  const occurrences = [];
  views.forEach((view, vi) => {
    if (!view || typeof view !== "object") return;
    const vname = typeof view.name === "string" ? view.name : `#${vi}`;
    if (Array.isArray(view.order)) {
      view.order.forEach((item, oi) => {
        if (typeof item === "string" && !isBuiltin(item)) {
          occurrences.push({ token: normalizeProp(item), location: `views[${vi}] ("${vname}") order[${oi}]: "${item}"` });
        }
      });
    }
    if (view.groupBy && typeof view.groupBy === "object" && typeof view.groupBy.property === "string" && !isBuiltin(view.groupBy.property)) {
      occurrences.push({ token: normalizeProp(view.groupBy.property), location: `views[${vi}] ("${vname}") groupBy.property: "${view.groupBy.property}"` });
    }
    if (view.summaries && typeof view.summaries === "object" && !Array.isArray(view.summaries)) {
      for (const key of Object.keys(view.summaries)) {
        if (!isBuiltin(key)) {
          occurrences.push({ token: normalizeProp(key), location: `views[${vi}] ("${vname}") summaries key: "${key}"` });
        }
      }
    }
  });
  for (const key of Object.keys(properties)) {
    if (!isBuiltin(key)) {
      occurrences.push({ token: normalizeProp(key), location: `properties: "${key}"` });
    }
  }
  const counts = {};
  for (const occ of occurrences) counts[occ.token] = (counts[occ.token] || 0) + 1;
  const flaggedProps = occurrences.filter((occ) => counts[occ.token] === 1);

  // --- report ---
  console.log(`Checked ${filePath}: ${formulaNames.size} formula(s) defined, ${views.length} view(s), ${formulaRefs.length} formula.X reference(s) found.`);

  if (unresolved.length > 0) {
    const defined = [...formulaNames].join(", ") || "none";
    console.log(`FAIL: ${unresolved.length} unresolved formula.X reference(s):`);
    for (const u of unresolved) {
      console.log(`  - line ${u.lineNo}: formula.${u.name} is not defined under "formulas:" (defined: ${defined})`);
    }
  } else {
    console.log("PASS: every formula.X reference resolves to a defined formula.");
  }

  if (flaggedProps.length > 0) {
    console.log(`NOTE: ${flaggedProps.length} property reference(s) appear only once in the file's own schema — not declared under "properties:" and not repeated elsewhere. Verify they exist in your notes' frontmatter, or check for a typo:`);
    for (const f of flaggedProps) {
      console.log(`  - ${f.location}`);
    }
  }

  process.exit(unresolved.length > 0 ? 1 : 0);
}

main();
