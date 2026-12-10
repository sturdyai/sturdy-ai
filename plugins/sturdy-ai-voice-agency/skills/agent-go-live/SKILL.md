---
name: agent-go-live
description: Walk the go-live checklist for an ElevenLabs voice agent (disclosure, guardrails, privacy, phone number, monitoring) and finish with one unmocked live call before saying it is live. Use when the owner says "can we go live", "is the agent ready for the client", "publish the agent", "final checks", "point the phone number at it", "the sims pass, are we done". NOT for the test runs themselves (→ agent-test-loop) or later edits (→ agent-change-control).
---

# Agent go-live

Mocked simulations never touch the real systems. A change is live only after one unmocked call has hit the real tools.

1. **Gate.** The last test loop ended green on the exact live model and settings, with zero silent faults. If not, stop and go to `agent-test-loop`.
2. **Settings walk.** Read the settings log row by row: model and backup model, voice, language, timezone, turn taking, call length, first message, guardrails, after-call analysis, transfer and fallback numbers. Fix any row that is blank or unconfirmed.
3. **Disclosure and consent.** ElevenAgents terms require telling callers, before the conversation, that they are talking to AI and that the call is recorded and may be shared with ElevenLabs and its LLM providers. Put it in the first message. Recording, retention, audio saving and redaction settings agreed with the end business in writing; Zero Retention Mode for sensitive data. Opt-out and erasure routes work. No price figure is spoken. Outbound: the calling rules where the callee is.
4. **Keys and scopes.** For each tool, list the scopes it needs and check the key has exactly those. A key with too few scopes passes mocked tests and fails live. Keys sit in workspace secrets or environment variables, never in a prompt or URL.
5. **Phone number.** Twilio: import a purchased number for inbound and outbound (a verified caller ID is outbound only) using a Twilio API key (SID starting `SK`), not the account auth token. Assign the agent; pin the number to the live branch and environment. Check concurrency and call queueing for the business's busiest hour. SIP: follow the provider's page.
6. **Monitoring on.** `flag_issue_for_review` enabled, success evaluation and data collection set, a post-call webhook to the CRM if the business needs one, and an error-rate alert to the owner.
7. **Publish** the tested version to `main` (→ agent-change-control, step 6). Note its version ID in the settings log.
8. **One unmocked live call.** Ring the real number (or call each webhook directly with the same key). Book a real test slot, check the booking and the CRM record exist afterwards, then cancel the test booking. Read the transcript and the tool calls in the conversation record.
9. **Say live only after step 8 passes.** Record the date, version ID and who made the call. Tell the owner what is live and what is still version 2.
10. **First week.** Read every real call transcript and the Issues queue daily; turn each silent fault into a test (→ agent-test-loop) and fix it on the test branch.

## Verify before returning
Disclosure in the first message; live call made and checked in the real systems; version ID and date logged; rollback version named; Issues and alerts on.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
