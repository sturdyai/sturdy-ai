---
name: contact-format
description: Use when the owner says "format my contacts", "contact template", "clean up my contacts", "tidy my contact book", "relabel my contacts", "set up the Mac Contacts template", "what do I tick when I share my card". One rule for every address book (Personal or the exact business name, never Work; one-line Company; fixed order; Met / Talked about notes), the Mac Contacts template, what to untick when sharing, and a safe clean-up of a Google book (backup first, relabel and reorder only, never deletes, in batches). NOT for adding one new person with research and photos, or syncing two books (→ the AIOS's own contacts skills, if it has them).
---

# Contact format

One template for every contact card, so every book the owner keeps (business and personal, Google, Mac and iPhone) reads the same. The full rule, with made-up examples and the sharing guide, is `os/references/contact-template.md` in the AIOS (the plugin's copy: `$T/../setup/templates/aios/os/references/contact-template.md`). Read it before you touch a card. To show the owner, send the visual version: **Contact template · Sturdy Ai**, https://claude.ai/artifact/GPVANrBwNUNuJYoBB1ketW (example cards drawn as the iPhone shows them, plus the sharing guide). In short:

- **Labels are `Personal` or the exact business name**, never `Work`, `Mobile` or `Home`. Title Case, no symbols or emoji, 25 characters at most. Places: `Home Address`, `Home Landline`, `Family Home`, `<Place> Home`, `<Place> <Chalet|Villa…>`. Socials: the platform name. Booking links: `<Action> · <Who>`.
- **Company is one line**: employer first, then their own companies, main one first: `Example Ltd | Hale Studio`.
- **Order inside every field:** Personal (`Personal`, `Home Landline` / `Home Address`, the personal booking link), then Work (the employer, its booking link straight after), then Business (their own companies, main one first, each followed by its booking link), then `Family Home`, holiday homes, socials last.
- **Notes hold two lines only:** `Met: <where>, <Mon YYYY>` and `Talked about: <topics>`.
- **Never delete to fit the template:** relabel.
- **One home book per person:** friends and family in the personal book with full cards; each business book holds only that business's contacts, with work details only (blank where there are none; a sole trader's business mobile counts as work); dual-role people get a card in each, linked on the iPhone; the owner's own card lives only in the personal book as My Card. Full rule: the template's "Which book a card lives in".

Scripts: `T="${CLAUDE_SKILL_DIR:-$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-foundation/*/ | sort -V | tail -1)/skills/contact-format}"`.

## 1. One card

When the owner adds or edits one person, ask only for what's missing (where you met, what you talked about, their businesses and which number or email belongs to which), then write the card in the template's labels and order. Google: `gws people people createContact` or `updateContact`. If the AIOS has its own add-contact skill, that skill does the research and photo; this page sets the format.

## 2. Sharing the owner's own card

Answer from the template's "Sharing your own card" table: for **business**, untick the private `Personal` fields, home and family addresses and landlines, birthday and related people, and keep every business-labelled field; for **personal**, keep everything. NameDrop only ever sends name, poster and the one phone and email picked. If the owner's own card isn't labelled to the template yet, fix it first (section 1): the filter is only easy when the labels say what each field is.

## 3. Mac Contacts template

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

## 4. Clean up an existing book

Google Contacts through the owner's `gws` login (`--config-dir <dir>` for a second Google account). Works in the cloud and on the Mac. A Mac book that syncs from Google is cleaned here and follows; an iCloud or On My Mac book is relabelled by hand from the same plan.

**Personal data:** the backup, plan and log hold other people's details. Work in a scratch folder outside every git repo (`W=$(mktemp -d)`), never in the AIOS, a brain or a shared folder.

1. **Back up:** `python3 "$T/scripts/contacts_tidy.py" backup "$W"`. It saves every card as People API JSON and as a vCard (custom labels kept), plus the contact groups, then checks both files hold the same cards and every phone, email, address and URL; any gap stops it. **Copy both files to a private folder in the owner's own Google Drive** (`gws drive files create` a folder, upload each file into it with `--upload`), then `gws drive permissions list` on the folder must show only the owner. Tell the owner where it is.
2. **Plan (dry run):** `python3 "$T/scripts/contacts_tidy.py" plan "$W/contacts-backup-<time>.json" "$W/plan.json"`. It prints the counts (labels, reorders, Company lines, cards left alone, cards with no `Met:` note, which it never rewrites) and a **review list**.
   - **Mapped:** `mobile`, `pref` or an unlabelled UK mobile → `Personal`; home landline → `Home Landline`; the one home address → `Home Address`; any free-mail address (Gmail, Outlook, Hotmail, iCloud, Yahoo…) → `Personal`; work items → the company on the card, but emails and websites only when their domain matches it; LinkedIn, Instagram, X, TikTok, YouTube, Linktree links → the platform; two personal mobiles from different countries → `Personal UK`, `Personal Swiss`; custom labels → Title Case; a business name over 25 characters drops Ltd or Limited in the label.
   - **Left alone and listed:** work numbers with no single company on the card, anything labelled `other`, emails and sites whose domain doesn't match the company, two same-country personal mobiles, two home addresses, business names still over 25 characters, booking links, fax and pager numbers, several Company entries that carry job titles. Never guess an employer.
3. **Ask the owner** about the review list in one message, grouped (short names for long businesses; which label for each unclear value). Save the answers to `$W/answers.json` (format at the top of the script) and run **plan** again with `--answers "$W/answers.json"`. Anything they skip stays as it is.
4. **Show the first batch** before writing anything: `show "$W/plan.json" --batch 1` (10 cards). Wait for a clear yes.
5. **Apply that batch:** `apply "$W/plan.json" "$W/contacts-backup-<time>.json" --batch 1` (dry run), then the same with `--run`.
   - One `updateContact` per card, never `batchUpdateContacts`: a batch's `updateMask` covers every card in it, so a card sent without one of the masked fields has that field wiped. Each card is sent whole for every field it touches.
   - Output-only parts (`metadata`, `formattedType`, `canonicalForm`) are stripped; values from a person's own Google profile are never written.
   - Each card is re-read for a fresh etag just before writing; a card edited since the plan is skipped (re-run backup and plan).
   - Order: Google keeps the primary entry first and ignores `metadata.primary` on update. The script sends the field in the new order with `metadata.sourcePrimary: true` on the new first entry, which moves it in one write (tested live, Dec 2026), and the guard re-reads the card to confirm the order and every value.
   - Fallback, only if a card's order still won't change: back the card up, update it with that field set to an empty list, then update again with the entries in the new order (`metadata.primary: true` and `sourcePrimary: true` on the first), and re-read to check every value survived. Use it card by card, never in bulk: between the two writes the field is empty, so an interrupted run loses data until `restore` puts it back.
   - Guard: every card is read back; a lost value, a wrong label or a change outside the plan stops the run (exit 2) with the restore command.
6. **Carry on** batch by batch once the owner has seen batch 1 and said go. Report each batch in one line.
7. **Verify:** `verify "$W/contacts-backup-<time>.json"` re-reads the whole book and compares it with the backup: same card count and the same set of values in every field of every card. It must say `0 differences`.
8. **Undo** any card: `restore "$W/contacts-backup-<time>.json" people/c123,people/c456 --run` puts back what the backup held for the fields that differ.
9. **Tidy up:** delete the scratch folder. The Drive copy stays until the owner is happy; Google's own Contacts › Undo changes keeps 30 days as a second net.

## Rules
- Backup (JSON, vCard and groups, in the owner's private Drive) before any write; no write without the owner's yes on the batch they've seen.
- Relabel and reorder only. Never delete a value, a card or a group label.
- Never guess: unclear values go on the review list for the owner.
- No contact data in git, ever.

## Verify before returning
`python3 "$T/scripts/test_contacts_tidy.py"` passes. After a clean-up, `verify` says `0 differences`, the guard printed `0 problems` for every batch, and a fresh `plan` shows no changes left for the batches applied. Report: cards changed, items left for the owner, where the Drive backup is.
