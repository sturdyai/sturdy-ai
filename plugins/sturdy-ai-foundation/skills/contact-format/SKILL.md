---
name: contact-format
description: Use when the owner says "format my contacts", "contact template", "clean up my contacts", "tidy my contact book", "relabel my contacts", "fix my contact labels", "set up the Mac Contacts template", or asks how a contact card should be laid out. One rule for every address book: Title Case labels, Personal or the exact business name instead of Work, one-line Company, a fixed field order and Met / Talked about notes. Sets up the Mac Contacts template and cleans an existing Google book safely (backup first, relabel and reorder only, never deletes, in batches). NOT for adding one new person with research and photos, or syncing two books (→ the AIOS's own contacts skills, if it has them).
---

# Contact format

One template for every contact card, so every book the owner keeps (business and personal, Google and Mac and iPhone) reads the same. The full rule, with examples, is `references/contact-template.md`: read it before you touch a card. In short:

- **Labels are `Personal` or the exact business name**, never `Work`, `Mobile` or `Home`. Title Case, no symbols or emoji, 25 characters at most. Places: `Home Address`, `Home Landline`, `Family Home`, `<Place> Home`, `<Place> <Chalet|Villa…>`. Socials: the platform name. Booking links: `<Action> · <Who>`.
- **Company is one line**, main business first: `Example Ltd | Hale Studio`.
- **Order inside every field:** Personal, businesses, booking links, Home Landline, Family Home, holiday homes, socials.
- **Notes hold two lines only:** `Met: <where>, <Mon YYYY>` and `Talked about: <topics>`.
- **Never delete to fit the template:** relabel.

Scripts: `T="${CLAUDE_SKILL_DIR:-$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-foundation/*/ | sort -V | tail -1)/skills/contact-format}"`.

## 1. One card

When the owner adds or edits one person, ask only for what's missing (where you met, what you talked about, their businesses and which number or email belongs to which), then write the card in the template's labels and order. Google: `gws people people createContact` or `updateContact`. If the AIOS has its own add-contact skill, that skill does the research and photo; this page sets the format.

## 2. Mac Contacts template

Mac only: the template lives in the Contacts app's settings and has no script or API. The iPhone has no template; cards reach it already formatted through Google or iCloud.

Walk the owner through it (or do it with computer use if they ask): **Contacts › Settings › Template**.
1. Use **Add Field** for any row that's missing, and the red minus to remove rows the template skips (Nickname, Phonetic names, Fax, Pager, Instant Message).
2. Set each row's label with its pop-up › **Custom…**, in this order:
   - Phone: `Personal`, `Work`, `Family Home`
   - Email: `Personal`, `Work`
   - URL: `Personal`, `Work`, `LinkedIn`
   - Address: `Home Address`, `Work`, `Family Home`
   - plus Job Title, Company, Birthday, Related Name `Partner`, and Note.
3. Say two things: empty rows vanish when a card is saved, so they fill what they have and skip the rest; and `Work` is only the template's placeholder, so on every saved card it's renamed to the business's exact name (a saved card never keeps `Work`). The Note can't be pre-filled: type `Met:` and `Talked about:` when saving a card.
4. Leave Apple's built-in Birthday field as it ships: a custom date called Birthday breaks Calendar's birthdays.

## 3. Clean up an existing book

Google Contacts, through the owner's `gws` login (add `--config-dir <dir>` for a second Google account). Works in the cloud and on the Mac. A Mac book that syncs from Google is cleaned here and follows; an iCloud or On My Mac book is relabelled by hand from the same plan.

Personal data rule: the backup, plan and log hold other people's details. Keep them in a scratch folder outside every git repo (`chmod 700`), never in the AIOS, a brain or a shared folder, and delete them once the owner is happy (Google's own **Undo changes** keeps 30 days as a second net).

1. **Back up:** `python3 "$T/scripts/contacts_tidy.py" backup "$W"` (a full JSON copy of every card).
2. **Plan:** `python3 "$T/scripts/contacts_tidy.py" plan "$W/contacts-backup-<time>.json" "$W/plan.json"`. It prints how many labels, reorders and Company lines would change, how many cards have no `Met:` note (left alone: notes are never rewritten) and a **review list**: anything it won't guess (a gmail labelled work, a number when there are several businesses, a booking link, a business name over 25 characters, a fax).
3. **Ask the owner** about the review list in one message, grouped (short names for long businesses; which label for each unclear value). Save the answers to `$W/answers.json` (format at the top of the script) and run **plan** again with `--answers "$W/answers.json"`. Anything they skip stays as it is.
4. **Show the first batch** before writing anything: `python3 "$T/scripts/contacts_tidy.py" show "$W/plan.json" --batch 1` (10 cards). Wait for a clear yes.
5. **Apply that batch:** `apply "$W/plan.json" "$W/contacts-backup-<time>.json" --batch 1` (dry run), then the same with `--run`. Each card is re-read before writing (a card edited since the plan is skipped), sent whole, and read back. The guard stops on any lost value, wrong label or changed field outside the plan (exit 2) and prints the restore command.
6. **Carry on** batch by batch once the owner has seen batch 1 and said go. Report each batch in one line.
7. **Undo** any card: `restore "$W/contacts-backup-<time>.json" people/c123,people/c456 --run` puts back exactly what the backup held, field by field.

What it changes: labels of phones, emails, addresses and websites, the order inside those fields, and several name-only Company entries joined into one line. Nothing else: names, notes, photos, birthdays and group labels are untouched, values from a person's own Google profile are never written, and nothing is deleted.

## Rules
- Backup before any write; no write without the owner's yes on the batch they've seen.
- Relabel and reorder only. Never delete a value, a card or a group label.
- Never guess: unclear values go on the review list for the owner.
- No contact data in git, ever.

## Verify before returning
`python3 "$T/scripts/test_contacts_tidy.py"` passes. After a clean-up, a fresh `backup` and `plan` shows 0 changes for every batch applied, and the guard printed `0 problems` for each. Report: cards changed, items left for the owner, where the backup is and when to delete it.
