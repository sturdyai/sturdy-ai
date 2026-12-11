#!/usr/bin/env python3
"""Offline tests for voice-check.py. Run: python3 test_voice_check.py  (prints OK or the failures)."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "voice-check.py")

PROFILE = """---
type: voice-profile
owner: Sam Example
spelling: british
dashes: none
exclamations: rare
sentence_words: 8-18
never: [touch base, awesome]
allow: [journey]
---
# Voice
"""

AI_DRAFT = """Hi Alex,

I hope this email finds you well. I wanted to reach out about our journey together — it's not just a project, it's a partnership.

**What you get**

We will leverage cutting-edge tools to streamline your workflow and unlock seamless growth. Let's touch base soon!

Don't hesitate to get in touch!
"""

HUMAN_DRAFT = """Hi Alex,

Thanks for the call today. Your invoice is attached, and the first half is due by Friday 12 December.

Could you send the photos of the ten works before then? The biggest files you have are best.

Looking forward to Monday.

Sam
"""

QUOTED = """Sounds good, see you then.

Sam

> On Monday someone wrote:
> We will leverage seamless synergy — truly game-changing!
"""


def run(text, *args):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write(text)
    try:
        r = subprocess.run([sys.executable, CHECK, f.name, *args], capture_output=True, text=True)
        return r.returncode, r.stdout
    finally:
        os.unlink(f.name)


def main():
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(PROFILE)
        prof = f.name
    fails = []
    code, out = run(AI_DRAFT, "--profile", prof)
    for must in ("FLAG dash", "'leverage'", "'cutting-edge'", "'unlock'", "'seamless'", "hope this email finds you",
                 "FLAG never: owner never uses 'touch base'", "bold in an email", "FLAG exclamation", "'not just'"):
        if must not in out:
            fails.append(f"AI draft: expected {must!r}")
    if "'journey'" in out:
        fails.append("AI draft: 'journey' is on the owner's allow list but was flagged")
    if code != 1:
        fails.append("AI draft: expected exit 1")
    code, out = run(HUMAN_DRAFT, "--profile", prof)
    if code != 0:
        fails.append(f"human draft should PASS, got:\n{out}")
    code, out = run(QUOTED, "--profile", prof)
    if code != 0:
        fails.append(f"quoted reply text must be ignored, got:\n{out}")
    code, out = run("We organized the colour scheme and the favorite center.", "--profile", prof, "--kind", "doc")
    if "'organized'" not in out or "'favorite'" not in out or "'center'" not in out or "colour" in out:
        fails.append(f"spelling: wrong result:\n{out}")
    code, out = run("Pick a size and seize the prize.", "--profile", prof)
    if "spelling" in out:
        fails.append(f"spelling: false positive on size/seize/prize:\n{out}")
    code, out = run(AI_DRAFT, "--tells-only")
    if "(AI-assisted)" not in out:
        fails.append(f"tells-only: expected AI-assisted, got {out!r}")
    code, out = run(HUMAN_DRAFT, "--tells-only")
    if "tells: 0" not in out:
        fails.append(f"tells-only: expected 0 on the human draft, got {out!r}")
    os.unlink(prof)
    print("OK" if not fails else "\n".join(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
