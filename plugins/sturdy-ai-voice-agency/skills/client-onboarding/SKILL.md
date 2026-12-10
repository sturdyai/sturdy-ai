---
name: client-onboarding
description: Onboard an end business (for example a salon) onto a voice agent: scope, who owns which accounts, tools, consent, a handover and the first-week check. Use when the owner says "new client for the agent", "onboard the salon", "what do I need from them", "set up their calendar and phone number", "handover to the client", "what do we ask the business owner". NOT for building the agent itself (→ agent-build), pricing (→ client-proposal) or invoicing (→ client-invoice).
---

# Client onboarding (end business)

1. **One-page brief.** Collect from the business owner: opening hours, services and durations, who takes bookings, what the phone is used for now, the calls they miss, what the agent may and may not say, escalation number, language, accent and tone, names that are hard to say. Save it in the business brain. Use a placeholder such as `owner@example.com` in any template.
2. **Accounts the client owns.** The booking calendar, the phone number (their own Twilio or SIP account) and the CRM stay in the end business's own accounts where possible; the agency holds only the agent. Decide whose ElevenLabs workspace hosts the agent and who pays its usage. If the client needs UK or EU data residency, that is a separate ElevenLabs workspace: decide before the build. Record who owns what and who pays what.
3. **Access.** Ask for the minimum: a calendar invite or a native integration sign-in (Cal.com, Calendly, Google Calendar), a Twilio API key (not the account auth token) or a number forward, a booking-system key with named scopes. Keys go into ElevenLabs workspace secrets or the client's own key store. Never store a client credential in a brain or repo.
4. **Consent and notices.** Agree the AI-and-recording notice for the first message (callers must hear that it is AI and that the call is recorded and shared with the platform's providers), retention and audio-saving settings, how callers opt out and erase their data, and who answers a data request. Put it in writing.
5. **Demo before connecting.** A demo agent may simulate bookings out loud; say so to the client. Share the talk-to link so they can try it in a browser at no call cost. Connect real tools only once the client has signed and paid what the agreement says.
6. **Build and test** through `agent-build`, `agent-test-loop` and `agent-go-live`. Show the client the transcript of the live test call.
7. **Handover.** One page in plain English: what the agent does, what it never does, how to hear calls, how to flag a bad call, who to ring when it misbehaves, what a change costs and how long it takes.
8. **Week-one check** and a monthly review of transcripts, Issues, missed bookings and complaints.

## Verify before returning
Brief saved; account owners and data region listed; consent wording agreed; no credential written to a file in the brain.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
