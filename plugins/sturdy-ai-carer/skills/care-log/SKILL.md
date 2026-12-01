---
name: care-log
description: Keep a daily care log: medicines given, meals, mood, falls and anything to tell the next carer or doctor. Use when the user says "log today's care", "note that she took her tablets", "how has dad been this week", "handover for the next carer", "what happened with the fall". NOT for appointment prep (→ care-appointment-prep) or support checks (→ carer-support-check).
---

# Care log

1. Keep `.local/care-log.md`, newest first: date and time, what happened, medicines and doses as the user reports them, food and drink, mood, concerns.
2. Add entries as told. Never suggest doses or changes to medicines.
3. On request summarise the last week in five lines with any pattern worth telling the doctor.
4. Offer a one-page handover for another carer.

## Rules
- One fact, one brain: write only to the user's personal brain (see `BRAINS.md`); ask if unsure.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
- Draft, never send: leave emails and messages as drafts.
- Third-party personal data (a child's, a person you care for, a landlord's) stays on this computer only. Keep it under `.local/` in the AIOS folder; before writing check `.gitignore` lists `.local/`, and add it if not. Never write it to a brain that syncs to GitHub.
- The person cared for has their own privacy and wishes: record only what is needed and, where they can, tell them what you keep. Not medical, legal or financial advice. In an emergency, call 999.

## Verify before returning
Entries dated; no medical advice; file stays under `.local/`.
