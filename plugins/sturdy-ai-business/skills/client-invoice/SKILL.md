---
name: client-invoice
description: Raise a customer invoice, log it in the invoice register and leave a draft email. Use when the owner says "bill this customer", "raise an invoice for", "invoice them for", "chase that unpaid invoice", "which invoices are overdue", "record that this customer has paid". NOT for a priced quote (→ client-proposal), a report (→ client-report) or logging a one-off fact (→ save).
---

# Client invoice

1. Read the business brain's `wiki/` for the business name, address, payment details, VAT status and payment terms. Missing: ask once, then save them in the brain.
2. Find `wiki/invoice-register.md` (create it if absent: number, date, client, amount, status). The next number follows the last row; never reuse one.
3. Collect: client, what for, amount, date, due date. Use the agreed quote or proposal if one exists; otherwise ask.
4. Build the invoice as a file in the brain's `outputs/` (PDF or Google Doc if connected, else Markdown). Show it before saving.
5. Add the register row (status `draft`). Create an email draft to the client with the invoice attached or linked. Do not send.
6. Chasing: see "Chasing" below. Change nothing until the owner approves.
7. Marking paid: update the register row and add one line to the brain's `log.md`.

## Chasing
- **Check before you chase.** If a payment connector, bank feed or email shows a payment from that client in the last 14 days, mark the row "possibly paid, check" and leave them out. A row with no status or no due date is a gap to fix, not "nothing owed".
- **One email per client.** Put every overdue invoice in one email: number, amount and due date for each, then the total and how to pay. One call to action, never two.
- **Tone follows their history in the register** (last 12 months, at least 3 invoices, otherwise neutral): paid on time 75% or more is gentle (assume it slipped); late 25-50% is neutral (facts only); late more than half the time is firm (a clear pay-by date, no warmth, no blame).
- **Statutory interest, business clients only.** Under the Late Payment of Commercial Debts (Interest) Act 1998 a business may claim 8% over the Bank of England base rate plus fixed compensation per invoice (£40 under £1,000, £70 up to £9,999.99, £100 from £10,000). Offer it as an option on firm reminders; never for consumers. Check today's base rate and gov.uk before quoting, as the rules are being reformed.
- Show a summary table (client, amount, days late, tone), then each draft through `voice`. Drafts only.

## Verify before returning
Re-read the register: the new number is unique, the total equals the line items, the due date matches the terms, and the email is a draft.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and documents as drafts or files for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
- Customer, contact and order data never goes in git; exports live only in an approved store: follow `references/customer-data.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/references/customer-data.md`, two folders up from this skill).
