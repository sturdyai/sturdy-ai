---
name: agent-change-control
description: Change a live voice agent safely with ElevenLabs branches, drafts and versions: one test branch plus main, a freeze while tests run, safe tool edits, a settings log and a rollback. Use when the owner says "change the prompt", "try another model", "the client wants a new question", "update the live agent", "which branch are we on", "can I publish now", "roll it back". NOT for the first build (→ agent-build), the test runs (→ agent-test-loop) or the first go-live (→ agent-go-live).
---

# Agent change control

On a versioned agent, `main` is what callers reach. Any update that names no branch (an `agents_update_*` MCP tool, a CLI push, an API PATCH) commits a new live version on `main` at once. So every change goes through a branch. ElevenLabs' `architect-branches-versions-merge` and `architect-edit-existing-tool` skills cover the calls.

1. **Two branches only:** `main` (live) and ONE test branch, created from `main`'s latest version. Model trials, prompt fixes and rebuilds all happen on that branch; never a branch per trial. Resolve the branch by listing branches and matching its name before every write; never reuse an ID from memory.
2. **Change one area at a time** with the matching `agents_update_*` tool and the test branch's `branch_id`, or stage several edits in a draft (`agents_create_draft`, `agents_update_draft`) and publish it once (`agents_publish_draft`). Then run the failed-only loop (→ agent-test-loop).
3. **Tools are not versioned.** A webhook or client tool definition, and its test mocks, live on the tool record: editing it changes every agent and branch that uses it, `main` included. Check dependents first (`agents_get_tool_dependents`), duplicate the tool, edit the copy, attach the copy on the test branch, test, then swap on `main` at promotion. A tool update must keep its mocks: re-send them or they are wiped. System tools (transfer, end call) are versioned with the branch. If only a URL or key differs between test and live, use environment variables instead of a copy.
4. **Freeze during tests.** While a suite runs on a branch, no publish, tool edit or test edit. Ask whether a run is in flight; if you cannot tell, queue the change.
5. **Settings log.** Every setting the owner states (voice, model, wording, limits) gets a row the same turn: setting, value, date, who decided, branch. Mark a row live only after the platform returns the new value on `main`.
6. **Promote.** Only after a green loop and the go-live live call (→ agent-go-live). If `main` has moved, rebase the test branch first. Preview the merge (`agents_merge_branch_preview`) and read every overridden field. Open a merge proposal when someone else must review (the author cannot approve their own); otherwise merge directly. Merging archives the test branch and moves its traffic; create a fresh test branch for the next change. Note the version ID before and after.
7. **Gradual rollout** (busy lines only): split traffic between branches (it must total 100%; step 10, 50, 100) and watch calls between steps.
8. **Rollback.** Keep the previous live version ID in the log. If a real call shows a silent fault, put traffic back on the last good version first, then diagnose on the test branch.
9. **Tell the client** what changed in one line and when.

## Verify before returning
One test branch only; no run in flight; tool dependents checked before any tool edit; settings log updated; previous version ID recorded.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
