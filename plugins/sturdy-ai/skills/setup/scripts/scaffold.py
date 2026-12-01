#!/usr/bin/env python3
"""scaffold.py: render the setup wizard's templates into a folder. Standard library only.

WHY THIS EXISTS
The wizard (SKILL.md) interviews the owner and then has to write ~40 files with their answers in
them. Doing that by hand each run is slow and drifts. This script does the writing the same way
every time, so the wizard only has to collect answers and run git/gh.

USAGE
  scaffold.py aios  <answers.json> <target-dir>     the AIOS repo (CLAUDE.md, settings, os/ ...)
  scaffold.py brain <answers.json> <target-dir>     one brain repo (README, index, log, wiki/)
  add --check to render into a temp dir and only report unresolved placeholders.

answers.json is a flat object of PLACEHOLDER -> string, e.g. {"FULL_NAME": "Jane Doe", ...}.
DATE defaults to today. Every {{UPPER_CASE}} placeholder left unfilled is listed and the run
exits 2 (nothing is half-written silently). Lower-case {{placeholders}} in page templates
(like {{Page Title}}) are left alone on purpose: they are for the AI to fill later.

Existing files in the target are never overwritten (exit 3 names them) unless --force.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE.parent / "templates"

# Template file -> destination, for names that cannot live in a template folder as they are
# (a dotfile, or a name that would clash with the tooling). Everything else keeps its path.
RENAMES = {
    "aios": {
        "claude-settings.json.tmpl": ".claude/settings.json",
        "gitignore.tmpl": ".gitignore",
        "brains-README.md.tmpl": "brains/README.md",
        "os-handoff.md.tmpl": "os/handoff.md",
        "os-aios-intake.md.tmpl": "os/aios-intake.md",
        "os/cloud-env-setup.sh.tmpl": "os/cloud-env/setup.sh",
    },
    "brain": {},
}
PLACEHOLDER = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
SKIP_NAMES = {".DS_Store"}


def render(text: str, answers: dict, missing: set) -> str:
    def sub(m):
        key = m.group(1)
        if key in answers:
            return str(answers[key])
        missing.add(key)
        return m.group(0)
    return PLACEHOLDER.sub(sub, text)


def plan(kind: str):
    """Yield (source, relative destination) for every template file of this kind."""
    root = TEMPLATES / kind
    renames = RENAMES[kind]
    for src in sorted(root.rglob("*")):
        if not src.is_file() or src.name in SKIP_NAMES:
            continue
        rel = src.relative_to(root).as_posix()
        dest = renames.get(rel, rel)
        if dest.endswith(".tmpl") and rel not in renames:
            dest = dest[: -len(".tmpl")]
        yield src, dest


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=["aios", "brain"])
    ap.add_argument("answers")
    ap.add_argument("target")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    answers = json.loads(Path(args.answers).read_text())
    answers.setdefault("DATE", datetime.date.today().isoformat())

    target = Path(tempfile.mkdtemp(prefix="aios-check-")) if args.check else Path(args.target)
    target.mkdir(parents=True, exist_ok=True)

    missing, clashes, written = set(), [], []
    for src, dest in plan(args.kind):
        out = target / dest
        if out.exists() and not args.force and not args.check:
            clashes.append(dest)
    if clashes:
        print("EXISTS (not overwritten; use --force):", *clashes, sep="\n  ")
        return 3

    for src, dest in plan(args.kind):
        out = target / dest
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            text = src.read_text()
        except UnicodeDecodeError:           # binary file: copy as is
            shutil.copy2(src, out)
            written.append(dest)
            continue
        out.write_text(render(text, answers, missing))
        if dest.endswith(".sh"):
            out.chmod(out.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        written.append(dest)

    if args.check:
        shutil.rmtree(target, ignore_errors=True)
    print(f"{'CHECKED' if args.check else 'WROTE'} {len(written)} files for '{args.kind}'")
    if missing:
        print("UNRESOLVED placeholders (add them to answers.json):", *sorted(missing), sep="\n  ")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
