---
name: driver-job-brief
description: Turn a confirmed booking into a one-page driver brief: times, route notes, passenger preferences and what to do if things go wrong. Use when the operator says "brief the driver for", "driver sheet for tomorrow's job", "job brief for the 6am pickup", "what does the driver need to know". NOT for pricing (→ chauffeur-quote-reply) or VIP preferences (→ vip-client-notes).
---

# Driver job brief

1. Take the booking details from the user or the booking system export they paste.
2. Add what the driver needs: pickup point and meeting instructions, flight number and who checks it, the route and known delays, drop-off, passenger name as it should be used, luggage and child seats.
3. Add the client's known preferences from `wiki/vip-clients.md` only if the user confirms the driver should see them (water, temperature, quiet journey).
4. Add a short contingency: who to call if the passenger is not at the pickup after 20 minutes, a flight is late, or traffic changes the plan.
5. Output one page the driver can read in a minute. Do not include the price.

## Rules
- One fact, one brain: write only to this pack's brain (see `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
- Client travel details and preferences are personal data: keep them in the business brain only, never in a message to anyone but the client.

## Verify before returning
Times, names and addresses match the booking; there is a contact number placeholder `[ops phone]`; no price shown.
