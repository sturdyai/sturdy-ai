---
name: agent-test-loop
description: Run the paid test loop for a voice agent on the ElevenLabs testing framework, with a spend guard, one folder, failures-only reruns and a bar that separates silent faults from catchable ones. Use when the owner says "test the agent", "run the test suite", "how many credits will this cost", "why did the tests fail", "is the agent ready", "run the tests again". NOT for building the agent (→ agent-build), the final live call (→ agent-go-live) or editing a live agent (→ agent-change-control).
---

# Agent test loop

Tests spend credits and have no retry cap. Price first, guard always. ElevenLabs' Architect skills (`architect-create-*-test`, `architect-mock-all-tools`, `architect-get-agent-ci-green`) cover how each call works; this skill sets what counts as a pass.

1. **One folder, attached.** Every test lives in the agent's one test folder and is attached to it (`platform_settings.testing.attached_tests`). Audit it: each test must tell you something real; back up and delete noise. A shared folder can carry other agents' tests: those are not yours to fix.
2. **Pick the test type by what you are checking.**
   - *Silent faults* the caller cannot hear: saying "booked" when no booking was made, a dropped CRM save, skipped qualifying, a tool error on the first try, a real send from a test, a price quoted. **Zero tolerance.** Write them as **tool-call tests** (was the tool called, with what) or as simulation success conditions on tool facts, never as a judge's view of wording. Add a custom guardrail for each one too.
   - *Catchable faults* the caller can hear and correct: a garbled read-back, clumsy wording. **Next-reply tests** judged by pass rate over repeats (`repeat_count`): green is 100%, amber 80% or more.
   - *Whole calls*: **simulation tests** with a short scenario, a turn cap and named success conditions.
   - *Real failures*: turn a bad live call into a test (`agents_generate_test_from_conversation`).
3. **Mocks.** Mock every tool that sends, books, charges or writes, with fallback **finish with error**, never "call real tool": a missing mock must fail, not send. Mocks key on the tool ID on this agent. Test each failure path with an `is_error` mock override.
4. **Price and guard.** Read the credit balance before and a few minutes after the last run (billing lags). State the worst-case cost (tests × repeats × turns on that model; estimate with `agents_calculate_llm_usage`) and keep one worst-case run of margin above the owner's floor. A run keeps going after the call returns: read its summary (`agents_get_test_run_summary`) at spaced intervals or poll in the background, never in a foreground loop. Cancel on a repeated tool error, a message cap or a time cap. Write the guard once and keep it in the brain.
5. **The loop** (always on the test branch: pass its `branch_id`).
   1. Run the whole folder once on the cheap model.
   2. Classify every failure from the run record before touching the agent: unmocked tool, timeout, another agent's test, stale assertion, or genuine agent fault. Only the last one changes the agent; the rest fix the test. Rerun only the failed tests until they pass.
   3. Rerun the whole folder. Repeat 2 and 3 until one whole-folder run is green.
   4. One full pass on the exact live model and settings, priced first. A cheap-model pass is never a pass on the live model.
   5. Final smaller pass with repeats: the core tests plus every test that failed in this cycle. Green means go to `agent-go-live`.
6. **Never** queue repeats you have not priced, rerun a failing test hoping it passes, change the build between comparison runs, or edit the agent, its tools or its tests while a run is in flight.
7. **Model comparisons** need the full grid (every model by effort level, same prompt, same tests), set before the first paid run, climbing cheapest first.

## Verify before returning
Cost stated before spend; mocks fail closed; guard used; silent-fault results reported separately from pass rates; each failing test named with its cause and bucket.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
