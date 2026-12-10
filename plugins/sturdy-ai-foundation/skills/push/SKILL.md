---
name: push
description: Use right after a change is verified, or on "push this", "ship it", "commit and push these files". Lands only the named files on GitHub main (AIOS repo or one brain repo) without touching the working tree. Never git add -A, pull, rebase or stash. NOT for pulling updates (use sync).
---

# Push: land only the files you touched

Runs the plugin's `push-paths.sh`: it copies the named files into a throwaway worktree cut from fresh `origin/main`, commits, pushes and removes the worktree. The live checkout is never stashed, rebased or reset, and a push never undoes newer work on main (a clash is reported, not overwritten). It refuses secret-looking file names and content.

## Steps

1. Work out the **repo**: the AIOS repo (the folder holding `BRAINS.md`) or one brain (`brains/<name>/`). One call, one repo. Files in two repos means two calls.
2. Work out the **paths**, relative to that repo's root. Only files you changed in this task.
3. Run, from the AIOS root:

   - AIOS repo:
     `bash "${CLAUDE_PLUGIN_ROOT}/scripts/push-paths.sh" "<message>" <path> [<path>…]`
   - A brain:
     `AIOS_REPO="$PWD/brains/<name>" bash "${CLAUDE_PLUGIN_ROOT}/scripts/push-paths.sh" "<message>" <path> [<path>…]`

4. Read the verdict on stdout: `PUSHED <sha>` or `NOTHING-TO-COMMIT`. Report the short hash.
5. On `CLOUD-CONFLICT`, `SECRET-FILENAME`, `SECRET-CONTENT`, `REBASE-FAILED` or `PUSH-FAILED`: stop, say which file and why, and ask the owner. Never retry with force.

## Rules

- Verified work only. Half-done work is not pushed.
- Commit message: one short line saying what changed and why.
- A `BLOCKED` line from the catch-up hook names one file that needs the owner's decision: ask, don't guess.
