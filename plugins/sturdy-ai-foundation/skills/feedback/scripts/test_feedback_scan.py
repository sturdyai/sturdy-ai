#!/usr/bin/env python3
"""Offline tests for feedback-scan.py. Run: python3 test_feedback_scan.py  (prints OK or the failures)."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = os.path.join(HERE, "feedback-scan.py")

DIRTY = """Subject: [AIOS feedback] Problem: sturdy-ai-business/client-invoice: wrong VAT line
The invoice for sam@example.com at 1 Any Street, BA11 1AA, phone 07700 900123, showed £1,250.00.
Path /Users/you/AIOS/shop-aios failed. Key sk_live_abcdefghijklmnop. Sort 12-34-56, account 12345678.
Link https://example.com/callback?token=abc123
"""

CLEAN = """Subject: [AIOS feedback] Problem: sturdy-ai-business/client-invoice 0.2.4: VAT line missing
To: feedback@sturdyai.uk
What I was doing: raising an invoice for a customer on the Mac (Claude Code 2.3).
What happened: the PDF had no VAT line although the business is VAT registered.
Expected: VAT shown as included. Every time. Workaround: added the line by hand.
"""

EXPECTED_LABELS = [
    "email address", "phone number", "UK postcode", "sort code", "account or card number",
    "money amount", "home-folder path with a name", "link with a token or query", "secret-shaped string",
]


def run(text):
    p = subprocess.run([sys.executable, "-I", SCAN, "-"], input=text, capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    failures = []
    code, out = run(DIRTY)
    if code != 1:
        failures.append(f"dirty draft: expected exit 1, got {code}")
    for label in EXPECTED_LABELS:
        if f"- {label}:" not in out:
            failures.append(f"dirty draft: missed {label}")
    code, out = run(CLEAN)
    if code != 0:
        failures.append(f"clean draft: expected exit 0, got {code}: {out.strip()}")
    if failures:
        print("\n".join(failures))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
