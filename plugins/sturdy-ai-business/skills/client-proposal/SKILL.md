---
name: client-proposal
description: Turn a client's brief or enquiry into a priced, branded proposal ready to approve. Use when the owner says "draft a proposal", "quote for this job", "write up an offer for", "respond to this brief or tender", "price this up". NOT for billing work already agreed (→ client-invoice), a delivery report (→ client-report) or a call brief (→ client-call-brief).
---

# Client proposal

1. Read the brief in full. List what the client asked for, what they did not say, and any deadline. Ask at most three questions, only on gaps that change the price.
2. Price from history: find two or three comparable past jobs in the brain (proposals, the invoice register) and show the owner which ones you used and why. Use only prices the owner has set; with no comparable and no rate card, leave the price `[to confirm]` and build the rest.
3. Write one to two pages on the owner's own template if they have one: the problem in the client's words, what you will do, **not included** (never skip it: scope disputes start with what nobody wrote down), timeline and what it depends on, price, terms (deposit, payment schedule, valid until), next step.
4. Price as one fixed figure with a clear scope line, unless the owner prefers a day rate. State what costs extra. Amounts in £, saying whether VAT is included.
5. Risks go to the owner, not the client: list anything that could cost money (tight dates, vague scope, a price below past jobs) above the draft.
6. Save to the brain's `outputs/`. Show it, apply edits, then draft the covering email through `voice`. Do not send.
7. Add one line to the brain's `log.md`: client, date, figure, status `sent` or `draft`. When the client accepts, offer the deposit invoice (→ client-invoice).

## Verify before returning
Every claim traces to the brief or the brain; the figure appears once and matches everywhere; the next step is one clear action; no placeholder text remains.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and documents as drafts or files for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
- Customer, contact and order data never goes in git; exports live only in an approved store: follow `references/customer-data.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/references/customer-data.md`, two folders up from this skill).
