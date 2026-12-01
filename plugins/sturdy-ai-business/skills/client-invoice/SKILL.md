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
6. Chasing: list rows past due, draft a polite reminder per client, change nothing until the owner approves.
7. Marking paid: update the register row and add one line to the brain's `log.md`.

## Verify before returning
Re-read the register: the new number is unique, the total equals the line items, the due date matches the terms, and the email is a draft.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and documents as drafts or files for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
