---
name: agent-change-control
description: Change a live voice agent safely: one test branch plus live, a freeze while tests run, a settings log and a rollback. Use when the owner says "change the prompt", "try another model", "the client wants a new question", "update the live agent", "which branch are we on", "can I publish now", "roll it back". NOT for the first build (→ agent-build), the test runs (→ agent-test-loop) or the first go-live (→ agent-go-live).
---

# Agent change control

1. **Two branches only:** live, and ONE test branch. Model trials, prompt fixes and rebuilds all happen on that one test branch by changing its settings; never fork a branch per trial. Archive any extra branch as soon as it is finished.
2. **Freeze during tests.** While a suite runs on a branch, make no publish, no tool edit and no test edit on it. Ask whether a run is in flight; if you cannot tell, queue the change. Tool edits go live at once and are not versioned.
3. **Settings log.** Every setting the owner states (voice, model, wording, limits) gets a row in the settings log the same turn: setting, value, date, who decided. Mark a row live only after the platform returns the new value.
4. **Change one thing at a time**, then run the failed-only loop (→ agent-test-loop). A tool update must keep its test replies: re-send them or they are wiped.
5. **Promote.** Merge the test branch to live only after a green loop and the go-live live call (→ agent-go-live). Note the version id before and after.
6. **Rollback.** Keep the previous live version id in the log. If a real call shows a silent fault, roll back first, then diagnose on the test branch.
7. **Tell the client** what changed in one line and when.

## Verify before returning
One test branch only; no run in flight; settings log updated; previous version id recorded.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
