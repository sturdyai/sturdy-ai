---
name: client-report
description: Write a structured report or memo for a client from the brain's notes and research, ready to send. Use when the owner says "write the client report", "progress report for", "write up what we did for", "monthly update for a client", "client memo". NOT for pricing work (→ client-proposal), an invoice (→ client-invoice) or a quick note to the brain (→ save).
---

# Client report

1. Ask who it is for, what decision it should help them make and the period covered. If a template exists in the brain's `outputs/`, reuse its shape.
2. Gather material only from the brain's `wiki/`, the client's notes and any files the owner names. Mark thin areas `[to confirm]` rather than filling them.
3. Structure: one-paragraph summary first (what happened, what it means, what to do next), then findings, then actions with an owner and a date each, then appendix.
4. Plain words, short paragraphs, numbers with their source. No jargon the client has not used themselves.
5. Save to `outputs/`. Offer a draft email to send it. Do not send.

## Verify before returning
Open the summary alone: could the client act on it without reading further? Every figure has a source; every action has an owner and a date.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and documents as drafts or files for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
- Customer, contact and order data never goes in git; exports live only in an approved store: follow `references/customer-data.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/references/customer-data.md`, two folders up from this skill).
