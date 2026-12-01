---
name: agent-go-live
description: Walk the go-live checklist for a voice agent and finish with one unmocked live call before saying it is live. Use when the owner says "can we go live", "is the agent ready for the client", "publish the agent", "final checks", "point the phone number at it", "the sims pass, are we done". NOT for the test runs themselves (→ agent-test-loop) or later edits (→ agent-change-control).
---

# Agent go-live

Mocked simulations never touch the real systems. A change is live only after one unmocked call has hit the real tools.

1. **Gate.** Confirm the last test loop ended green on the exact live model and settings, with zero silent faults. If not, stop and go to `agent-test-loop`.
2. **Settings walk.** Read the settings log row by row: model, voice, language, turn taking, call length, recording and consent notice, after-call analysis, transfer and fallback numbers. Fix any row that is blank or unconfirmed.
3. **Keys and scopes.** For each tool, list the scopes it needs and check the key has exactly those. A key with too few scopes passes mocked tests and fails live.
4. **Legal and caller basics.** The agent says it is an AI at the start; recording and consent wording is agreed with the end business; opt-out and erasure routes work; no price figure is spoken.
5. **Publish** the tested version. Note its version id in the settings log.
6. **One unmocked live call.** Ring the real number (or call each webhook directly with the same key). Book a real test slot, check the booking and the CRM record exist afterwards, then cancel the test booking. Read the transcript.
7. **Say live only after step 6 passes.** Record the date, version id and who made the call. Tell the owner what is live and what is still version 2.
8. **First week.** Read every real call transcript for the first week and log silent faults.

## Verify before returning
Live call made and checked in the real systems; version id and date logged; rollback version named.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
