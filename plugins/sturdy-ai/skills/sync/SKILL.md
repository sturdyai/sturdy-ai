---
name: sync
description: Use at the START of a session or on a new laptop: "sync", "pull the brains", "catch up", "let's start", "I'm on a new laptop". Fast-forwards the AIOS repo and every brain repo from GitHub without stashing or overwriting, clones any missing brain, and reads the handoff. NOT for ending a session (use session-handoff) and NOT for pushing files (use push).
---

# Sync: refresh and persist the AIOS and its brains

The AIOS repo and each brain under `brains/` are separate git repos. This keeps all of them level with GitHub and nothing else.

## Steps

1. **Catch up each repo safely.** For the AIOS root and every `brains/<name>/` that has a `.git`:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/safe-ff.py" <repo>`
   Verdicts: `UP-TO-DATE`, `FAST-FORWARDED`, `BLOCKED` (names one file that has local changes main also changed: ask the owner), `ERROR`. Never `git pull`, rebase, stash or reset.
2. **New laptop or missing brain?** Read `BRAINS.md`. For each brain whose folder is missing, `gh repo clone <repo> brains/<name>`. For each repo under `os/workspace/` listed in `CLAUDE.md`, the same. Never clone into a non-empty folder.
3. **Read `os/handoff.md`** (the hook usually loaded it already), then the `index.md` of the brain the task touches.

## Ending a session

Use `/sturdy-ai:session-handoff` (it saves, pushes and rewrites the handoff). This skill only brings things up to date.

**Routing:** only in-scope facts go in a brain. Cross-stream facts go to their own brain.
