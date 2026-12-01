---
name: agent-build
description: Build or rebuild a voice agent for a client from the vendor's live docs, with free validation before any paid run. Use when the owner says "build an agent for", "set up an ElevenLabs agent", "rebuild the agent", "the agent keeps failing, start again", "design the call flow", "which model should the agent use". NOT for running tests (→ agent-test-loop), changing a live agent (→ agent-change-control) or onboarding the end business (→ client-onboarding).
---

# Agent build

1. **Docs first, live.** Fetch the vendor's docs index (ElevenLabs: `https://elevenlabs.io/docs/llms.txt`, then the agents section) before any build, test design or "does it support X" answer. Never work from memory or an old snapshot: features change weekly. Note the page you relied on. Where your design differs from the vendor's stated pattern, follow the vendor unless the owner decides otherwise.
2. **Baseline before a rebuild.** If an agent is already live, run it through the same test first and record the number. Read the vendor's "when to use this feature" page before choosing the architecture.
3. **Scope lock.** Write one page, agreed with the owner: what the agent must do on a call (usually greet, look the caller up, take details, book, hand off or take a message), what it must never do (state a price, claim a booking that did not happen, send from a test) and what it takes a message for. Everything else is version 2.
4. **Free-form by default.** Script a step (a structured route) only where a skipped step is costly: identity, legal opt-out, payment, escalation. Keep few procedures active at once; the platform keeps only the most recent in context. One agent with specialist nodes beats several agents unless a specialist needs a different voice or language.
5. **Tools.** Give each tool the least scope that its endpoints need and list those scopes. Every structured tool call needs a failure branch, or an error ends the call. Persist decisions with a tool call or variable, not inside a branch arm.
6. **Build on the cheapest capable model.** Debug there; the live model gets one full pass later (→ agent-test-loop).
7. **Validate free.** Save a draft to compile and validate before anything paid. Fix every validation error first.
8. **Record settings.** Add every setting the owner chooses (model, voice, turn taking, call limits) to the settings log the same turn (→ agent-change-control).

## Verify before returning
Docs page cited; scope page agreed; draft validates; every tool has a failure branch; settings logged.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
