#!/usr/bin/env python3
"""Privacy scan for a feedback summary before it leaves the AIOS.

Reads the draft (subject and body) from a file path or stdin and lists
anything that looks like personal data or a secret. Exit 0 = clean,
exit 1 = hits to fix or confirm with the owner, exit 2 = bad usage.

It is a safety net, not a guarantee: names of people and businesses
can't be caught by a pattern, so the skill's read-through still applies.

Usage:
  python3 feedback-scan.py draft.txt
  printf '%s' "$DRAFT" | python3 feedback-scan.py -
"""
import re
import sys

# Addresses that are allowed to appear (where the feedback goes).
ALLOWED_EMAILS = {"feedback@sturdyai.uk", "team@sturdyai.uk"}

# (label, pattern). Order is the order hits are reported in.
CHECKS = [
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone number", re.compile(r"(?<![\w.])(?:\+44\s?\(?0?\)?\s?\d{2,4}|\(?0\d{2,4}\)?)[\s-]?\d{3,4}[\s-]?\d{3,4}(?![\w.])")),
    ("UK postcode", re.compile(r"\b[A-Z]{1,2}\d[A-Z\d]?\s*\d[A-Z]{2}\b")),
    ("sort code", re.compile(r"\b\d{2}-\d{2}-\d{2}\b")),
    ("account or card number", re.compile(r"\b(?:\d[ -]?){8,19}\b")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b")),
    ("money amount", re.compile(r"[£$€]\s?\d[\d,]*(?:\.\d{2})?")),
    ("home-folder path with a name", re.compile(r"(?:/Users/|/home/|C:\\Users\\)(?!user\b|runner\b)[A-Za-z0-9._-]+")),
    ("link with a token or query", re.compile(r"https?://\S+[?#]\S*(?:token|key|sig|auth|code|session)\S*", re.I)),
    ("secret-shaped string", re.compile(
        r"(?:sk-ant-[A-Za-z0-9_-]{10,}|sk_(?:live|test)_[A-Za-z0-9]{10,}|rk_(?:live|test)_[A-Za-z0-9]{10,}"
        r"|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{30,}|xox[abpr]-[A-Za-z0-9-]{10,}"
        r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|refresh_token|client_secret|eyJ[A-Za-z0-9_-]{20,}\.)")),
    ("National Insurance number", re.compile(r"\b[A-CEGHJ-PR-TW-Z]{2}\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-D]\b")),
]


def scan(text):
    """Return a list of (label, match) for every hit, allowed emails skipped."""
    hits = []
    seen = set()
    for label, pattern in CHECKS:
        for m in pattern.finditer(text):
            value = m.group(0).strip()
            if label == "email address" and value.lower() in ALLOWED_EMAILS:
                continue
            # A long digit run already reported as a phone number is not reported twice.
            key = (label, value)
            if key in seen or any(value in v for (_, v) in seen):
                continue
            seen.add(key)
            hits.append((label, value))
    return hits


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    text = sys.stdin.read() if argv[1] == "-" else open(argv[1], encoding="utf-8").read()
    hits = scan(text)
    if not hits:
        print("CLEAN: no personal data or secret patterns found. Still read it through for names.")
        return 0
    print(f"CHECK {len(hits)}: replace each with a role or placeholder, or confirm with the owner it can go:")
    for label, value in hits:
        shown = value if len(value) <= 60 else value[:57] + "..."
        print(f"- {label}: {shown}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
