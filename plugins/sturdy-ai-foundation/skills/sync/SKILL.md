---
name: sync
description: Use at the START of a session or on a new laptop: "sync", "pull the brains", "catch up", "let's start", "I'm on a new laptop". Fast-forwards this AIOS repo, its sibling AIOS repos and any nested brain repo from GitHub without stashing or overwriting, clones any missing one, and reads the handoff. NOT for ending a session (use session-handoff) and NOT for pushing files (use push).
---

# Sync: refresh and persist the AIOS and its brains

An owner has one AIOS repo per area (personal, each company), side by side in one parent folder; brains are folders inside them. (An older AIOS may still keep each brain as its own repo under `brains/`.) This keeps all of them level with GitHub and nothing else.

## Steps

1. **Catch up each repo safely.** For this repo's root, every sibling AIOS repo listed in `BRAINS.md` that is on disk (`../<repo>/`), and every `brains/<name>/` that has its own `.git`:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/safe-ff.py" <repo>`
   Verdicts: `UP-TO-DATE`, `FAST-FORWARDED`, `BLOCKED` (names one file that has local changes main also changed: ask the owner), `ERROR`. Never `git pull`, rebase, stash or reset.
2. **New laptop or missing repo?** Read `BRAINS.md`. For each row whose folder is missing: a sibling (`../<repo>/brains/<name>/`) → `gh repo clone <owner>/<repo> ../<repo>`; an older own-repo brain (`brains/<name>/` with its own Repo) → `gh repo clone <repo> brains/<name>`. A brain folder of this repo that is missing is a problem to report, not to clone. For each repo under `os/workspace/` listed in `CLAUDE.md`, the same. Never clone into a non-empty folder. A repo you can't reach (no access, as for a colleague's personal repo) is skipped with one `NOTE` line, never treated as a failure.
3. **Read `os/handoff.md`** (the hook usually loaded it already), then the `index.md` of the brain the task touches.

## Ending a session

Use `/sturdy-ai-foundation:session-handoff` (it saves, pushes and rewrites the handoff). This skill only brings things up to date.

**Routing:** only in-scope facts go in a brain. Cross-stream facts go to their own brain.
