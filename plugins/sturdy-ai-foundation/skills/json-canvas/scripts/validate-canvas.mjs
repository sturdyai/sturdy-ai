#!/usr/bin/env node
/**
 * validate-canvas.mjs — JSON Canvas Spec 1.0 structural validator.
 *
 * Usage:
 *   node validate-canvas.mjs <file>.canvas
 *
 * Checks (no deps):
 *   1. File parses as JSON
 *   2. Every node/edge `id` is unique across both arrays
 *   3. Every edge's fromNode/toNode resolves to a defined node id
 *   4. Every node has its type's required fields (text/file/link/group)
 *   5. side/end/color values match the spec's allowed enums
 *
 * Exits 0 on pass, 1 on fail (parse error or any violation).
 */

import { readFileSync } from "node:fs";

const VALID_NODE_TYPES = ["text", "file", "link", "group"];
const VALID_SIDES = ["top", "right", "bottom", "left"];
const VALID_ENDS = ["none", "arrow"];
const VALID_BACKGROUND_STYLES = ["cover", "ratio", "repeat"];
const HEX_COLOR_RE = /^#[0-9A-Fa-f]{6}$/;
const PRESET_COLOR_RE = /^[1-6]$/;

const REQUIRED_BY_TYPE = {
  text: ["text"],
  file: ["file"],
  link: ["url"],
  group: [],
};

function isValidColor(value) {
  return PRESET_COLOR_RE.test(value) || HEX_COLOR_RE.test(value);
}

function main() {
  const filePath = process.argv[2];
  if (!filePath) {
    console.error("Usage: node validate-canvas.mjs <file>.canvas");
    process.exit(1);
  }

  let raw;
  try {
    raw = readFileSync(filePath, "utf8");
  } catch (err) {
    console.error(`FAIL: could not read file "${filePath}": ${err.message}`);
    process.exit(1);
  }

  let canvas;
  try {
    canvas = JSON.parse(raw);
  } catch (err) {
    console.error(`FAIL: "${filePath}" is not valid JSON — ${err.message}`);
    process.exit(1);
  }

  const violations = [];
  const nodes = Array.isArray(canvas.nodes) ? canvas.nodes : [];
  const edges = Array.isArray(canvas.edges) ? canvas.edges : [];

  if (canvas.nodes !== undefined && !Array.isArray(canvas.nodes)) {
    violations.push('Top-level "nodes" is present but is not an array.');
  }
  if (canvas.edges !== undefined && !Array.isArray(canvas.edges)) {
    violations.push('Top-level "edges" is present but is not an array.');
  }

  // --- ID uniqueness across nodes AND edges ---
  const seenIds = new Map(); // id -> first location it was seen

  function checkId(id, location) {
    if (id === undefined || id === null || id === "") {
      violations.push(`${location}: missing or empty "id".`);
      return;
    }
    if (seenIds.has(id)) {
      violations.push(
        `Duplicate id "${id}": used by ${seenIds.get(id)} and ${location}.`
      );
    } else {
      seenIds.set(id, location);
    }
  }

  const nodeIds = new Set();

  nodes.forEach((node, i) => {
    const location = `node[${i}]`;
    checkId(node.id, location);
    if (node.id !== undefined && node.id !== null && node.id !== "") {
      nodeIds.add(node.id);
    }

    // --- required generic fields ---
    for (const field of ["id", "type", "x", "y", "width", "height"]) {
      if (node[field] === undefined) {
        violations.push(`${location} (id: ${node.id ?? "?"}): missing required field "${field}".`);
      }
    }

    // --- type enum + type-specific required fields ---
    if (node.type !== undefined && !VALID_NODE_TYPES.includes(node.type)) {
      violations.push(
        `${location} (id: ${node.id ?? "?"}): invalid type "${node.type}" — must be one of ${VALID_NODE_TYPES.join(", ")}.`
      );
    } else if (node.type !== undefined) {
      for (const field of REQUIRED_BY_TYPE[node.type]) {
        if (node[field] === undefined) {
          violations.push(
            `${location} (id: ${node.id ?? "?"}, type: ${node.type}): missing required field "${field}".`
          );
        }
      }
    }

    // --- group-specific enum ---
    if (node.backgroundStyle !== undefined && !VALID_BACKGROUND_STYLES.includes(node.backgroundStyle)) {
      violations.push(
        `${location} (id: ${node.id ?? "?"}): invalid backgroundStyle "${node.backgroundStyle}" — must be one of ${VALID_BACKGROUND_STYLES.join(", ")}.`
      );
    }

    // --- color ---
    if (node.color !== undefined && !isValidColor(node.color)) {
      violations.push(
        `${location} (id: ${node.id ?? "?"}): invalid color "${node.color}" — must be preset "1"-"6" or hex like "#FF0000".`
      );
    }
  });

  edges.forEach((edge, i) => {
    const location = `edge[${i}]`;
    checkId(edge.id, location);

    for (const field of ["id", "fromNode", "toNode"]) {
      if (edge[field] === undefined) {
        violations.push(`${location} (id: ${edge.id ?? "?"}): missing required field "${field}".`);
      }
    }

    if (edge.fromNode !== undefined && !nodeIds.has(edge.fromNode)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): fromNode "${edge.fromNode}" does not resolve to any node id.`
      );
    }
    if (edge.toNode !== undefined && !nodeIds.has(edge.toNode)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): toNode "${edge.toNode}" does not resolve to any node id.`
      );
    }

    if (edge.fromSide !== undefined && !VALID_SIDES.includes(edge.fromSide)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): invalid fromSide "${edge.fromSide}" — must be one of ${VALID_SIDES.join(", ")}.`
      );
    }
    if (edge.toSide !== undefined && !VALID_SIDES.includes(edge.toSide)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): invalid toSide "${edge.toSide}" — must be one of ${VALID_SIDES.join(", ")}.`
      );
    }
    if (edge.fromEnd !== undefined && !VALID_ENDS.includes(edge.fromEnd)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): invalid fromEnd "${edge.fromEnd}" — must be one of ${VALID_ENDS.join(", ")}.`
      );
    }
    if (edge.toEnd !== undefined && !VALID_ENDS.includes(edge.toEnd)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): invalid toEnd "${edge.toEnd}" — must be one of ${VALID_ENDS.join(", ")}.`
      );
    }
    if (edge.color !== undefined && !isValidColor(edge.color)) {
      violations.push(
        `${location} (id: ${edge.id ?? "?"}): invalid color "${edge.color}" — must be preset "1"-"6" or hex like "#FF0000".`
      );
    }
  });

  console.log(`Checked ${filePath}: ${nodes.length} node(s), ${edges.length} edge(s).`);

  if (violations.length === 0) {
    console.log("PASS: no violations found.");
    process.exit(0);
  }

  console.log(`FAIL: ${violations.length} violation(s):`);
  for (const v of violations) {
    console.log(`  - ${v}`);
  }
  process.exit(1);
}

main();
