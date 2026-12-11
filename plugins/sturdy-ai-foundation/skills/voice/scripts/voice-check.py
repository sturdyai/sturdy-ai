#!/usr/bin/env python3
"""Mechanical voice check for a draft, used by the voice skill (Mode 2 step 5, Mode 1 step 2).

  python3 voice-check.py <draft.txt> [--profile os/references/voice.md] [--kind email|text|doc|post]
  python3 voice-check.py <message.txt> --tells-only     # prints "tells: N" (AI-assisted if N >= 3)

Checks only what a script can check reliably: dashes, stock AI words and phrases, the owner's
never-words, exclamation marks, American spellings for a British owner, headings and bold in
an email or text, and sentence length against the owner's range. Judgement (tone, register,
facts) stays with Claude. Exit 1 if any FLAG, so a caller can loop until clean. Standard library only.
"""
import re
import sys

STOCK_WORDS = [
    "delve", "delves", "delving", "leverage", "leveraging", "seamless", "seamlessly", "robust",
    "unlock", "unlocks", "elevate", "elevates", "empower", "empowers", "empowering", "streamline",
    "streamlined", "cutting-edge", "game-changer", "game-changing", "holistic", "synergy",
    "synergies", "tapestry", "landscape", "testament", "pivotal", "crucial", "vital", "meticulous",
    "meticulously", "navigate", "navigating", "foster", "fostering", "harness", "harnessing",
    "realm", "embark", "underscore", "underscores", "showcase", "showcases", "enhance", "enhances",
    "utilise", "utilize", "world-class", "best-in-class", "transformative", "revolutionary",
    "next-level", "additionally", "furthermore", "moreover",
]
STOCK_PHRASES = [
    r"\bnot just\b", r"\bisn't just\b", r"\bit'?s not about\b", r"\bnot only\b.{0,40}\bbut also\b",
    r"\bhope this (?:e-?mail |message )?finds you\b", r"\bi wanted to reach out\b", r"\breaching out\b",
    r"\bdon'?t hesitate\b", r"\bi hope this helps\b", r"\blet me know if you'?d like\b",
    r"\bhere'?s the thing\b", r"\bthe truth is\b", r"\blet'?s be honest\b", r"\bat your earliest convenience\b",
    r"\bcircling back\b", r"\bin this (?:e-?mail|message) i\b", r"\bsimple as that\b",
    r"\bgreat question\b", r"\bcertainly!", r"\bas an ai\b", r"\bplays? a (?:key|pivotal|crucial) role\b",
]
# -ise words written -ize, plus common US spellings. Words that are -ize in British too are excluded.
US_SPELLING = re.compile(
    r"\b(?!(?:size|sized|sizes|seize|seized|prize|prized|capsize|capsized|baize|maize)\b)"
    r"[a-z]{3,}(?:ize|izes|ized|izing|ization|izations)\b"
    r"|\b(?:color|colors|colored|favor|favors|favorite|favorites|behavior|behaviors|center|centers|"
    r"centered|analyze|analyzed|analyzing|catalog|traveled|traveling)\b",
    re.I,
)


def frontmatter(path):
    """Read the simple key: value frontmatter of a voice profile (no YAML library needed)."""
    out = {}
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        sys.exit(f"cannot read profile {path}")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return out
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.split(" #")[0].strip()
        if v.startswith("[") and v.endswith("]"):
            out[k.strip()] = [w.strip().strip("'\"").lower() for w in v[1:-1].split(",") if w.strip() and "<" not in w]
        else:
            out[k.strip()] = v.lower()
    return out


def body_lines(path):
    """The draft's lines, minus quoted replies ('> ...') and anything after a signature marker."""
    lines = []
    for raw in open(path, encoding="utf-8").read().splitlines():
        if raw.strip() in ("--", "-- "):
            break
        if raw.lstrip().startswith(">"):
            continue
        lines.append(raw)
    return lines


def sentences(text):
    text = re.sub(r"https?://\S+", "link", text)
    parts = re.split(r"(?<=[.!?])\s+|\n\s*\n|\n\s*(?:[-*•]|\d+[.)])\s+", text)
    return [p for p in (s.strip() for s in parts) if len(p.split()) >= 3]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    path, profile, kind, tells_only = argv[0], None, "email", False
    i = 1
    while i < len(argv):
        if argv[i] == "--profile":
            profile, i = argv[i + 1], i + 2
        elif argv[i] == "--kind":
            kind, i = argv[i + 1], i + 2
        elif argv[i] == "--tells-only":
            tells_only, i = True, i + 1
        else:
            sys.exit(f"unknown argument {argv[i]}")
    p = frontmatter(profile) if profile else {}
    allow = set(p.get("allow", []) if isinstance(p.get("allow"), list) else [])
    lines = body_lines(path)
    text = "\n".join(lines)
    words = max(1, len(re.findall(r"\b\w+\b", text)))
    flags, tells = [], 0

    def flag(kind_, detail, n=None):
        flags.append(f"FLAG {kind_}: {detail}" + (f" (line {n})" if n else ""))

    # Dashes used as clause glue: em dash, or a spaced en dash or hyphen between words.
    dash_hits = [(n, l) for n, l in enumerate(lines, 1) for _ in re.findall(r"—|\w – \w|\w - \w", l)]
    tells += min(2, len(dash_hits))  # one dash can be human; a habit of them is a tell
    dash_rule = p.get("dashes", "none")
    if dash_rule == "none" and dash_hits:
        flag("dash", f"{len(dash_hits)} dash(es); owner uses none: use a full stop, comma or colon", dash_hits[0][0])
    elif dash_rule == "rare" and len(dash_hits) > max(1, words // 150):
        flag("dash", f"{len(dash_hits)} dashes in {words} words; owner uses them rarely", dash_hits[0][0])

    for n, l in enumerate(lines, 1):
        low = l.lower()
        for w in STOCK_WORDS:
            if w not in allow and re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", low):
                tells += 1
                flag("ai-word", f"'{w}'", n)
        for ph in STOCK_PHRASES:
            if re.search(ph, low):
                tells += 1
                flag("ai-phrase", f"'{re.search(ph, low).group(0)}'", n)
        for w in p.get("never", []) if isinstance(p.get("never"), list) else []:
            if re.search(rf"(?<!\w){re.escape(w)}(?!\w)", low):
                flag("never", f"owner never uses '{w}'", n)
        if kind in ("email", "text"):
            if re.match(r"\s*#{1,6}\s", l):
                tells += 1
                flag("format", "heading in an email or text", n)
            if "**" in l or re.search(r"(?<![*\w])\*[^*\s][^*]*\*(?![*\w])", l):
                tells += 1
                flag("format", "bold in an email or text", n)
        if p.get("spelling") == "british":
            for m in US_SPELLING.finditer(l):
                flag("spelling", f"'{m.group(0)}' is American; owner writes British English", n)

    bangs = text.count("!")
    rule = p.get("exclamations", "")
    if (rule == "none" and bangs) or (rule == "rare" and bangs > 1):
        flag("exclamation", f"{bangs} exclamation mark(s); owner's rate is '{rule}'")

    rng = re.match(r"(\d+)\s*-\s*(\d+)", p.get("sentence_words", ""))
    sents = sentences(text)
    if rng and sents and kind != "text":
        lo, hi = int(rng.group(1)), int(rng.group(2))
        lens = [len(s.split()) for s in sents]
        avg = sum(lens) / len(lens)
        if avg > hi * 1.3 and len(lens) >= 3:  # long-winded is the tell; short is fine
            flag("length", f"average sentence {avg:.0f} words; owner's range is {lo}-{hi}")
        for s, ln in zip(sents, lens):
            if ln > hi * 2:
                flag("length", f"{ln}-word sentence: '{s[:50]}...'")

    if tells_only:
        print(f"tells: {tells}" + ("  (AI-assisted)" if tells >= 3 else ""))
        return 0
    for f in flags:
        print(f)
    print("PASS" if not flags else f"{len(flags)} flag(s)")
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
