---
name: agent-test-loop
description: Run the paid test loop for a voice agent with a spend guard, one folder, failures-only reruns and a bar that separates silent faults from catchable ones. Use when the owner says "test the agent", "run the test suite", "how many credits will this cost", "why did the tests fail", "is the agent ready", "run the tests again". NOT for building the agent (→ agent-build), the final live call (→ agent-go-live) or editing a live agent (→ agent-change-control).
---

# Agent test loop

Tests cost money and have no retry cap. Price first, guard always.

1. **One folder.** Every test lives in the agent's one test folder. Audit it: each test must tell you something real; delete noise (back it up first). Three kinds: real-tool core tests (only send tools mocked), mocked simulations, single-reply checks.
2. **Sort each criterion.**
   - *Silent faults* the caller cannot see: saying "booked" when no booking was made, a dropped CRM save, skipped research or qualifying, a tool error on the first try (even if the retry works), a real send from a test, a price quoted. **Zero tolerance.** Write these as tool-call facts (was it called, what came back), not as a judge's opinion on wording.
   - *Catchable faults* the caller can hear and correct: a garbled read-back, clumsy wording. Judge by pass rate over repeats, not perfection. A whole folder green in one pass is unrealistic at 95% per test.
3. **Price and guard.** Check the credit balance a few minutes after the last run (billing lags). State the worst-case cost and keep one worst-case run of margin above the owner's floor. Run every suite through a guard script that cancels on a repeated tool error, a message cap or a time cap; never wait with a plain poll. Write the guard once and keep it in the brain.
4. **The loop.**
   1. Run the whole folder once on the cheap model.
   2. Diagnose every failure from the run record (free). Fix the cause: prompt, tool, or the test itself if its criterion is wrong. Rerun only the failed tests until they pass.
   3. Rerun the whole folder. Repeat 2 and 3 until one whole-folder run is green.
   4. One full pass on the exact live model and settings, priced first. A cheap-model pass is never a pass on the live model.
   5. Final smaller pass: the core tests plus every test that failed in this cycle. Green means go to `agent-go-live`.
5. **Never** queue repeats, rerun a failing test hoping it passes, change the build between comparison runs, or edit the agent while a run is in flight.
6. **Model comparisons** need the full grid (every model by effort level, same prompt, same tests), set before the first paid run, climbing cheapest first.

## Verify before returning
Cost stated before spend; guard used; silent-fault results reported separately from pass rates; failing tests named with cause.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
