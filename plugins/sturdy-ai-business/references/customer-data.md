# Customer data: where it may live

Claude follows this page whenever a skill or a session touches **customer, contact or order data**: names with contact details, email or postal addresses, phone numbers, order and delivery records, customer lists, CRM or shop exports, call recordings and transcripts. It applies to every repo that runs the Sturdy Ai · Business plugin and every sector or Partner plugin built on it.

**What this page is not:** it does not make the business compliant or certified, and nothing Claude writes may say so. It sets habits that line up with UK GDPR, Cyber Essentials, ISO 27001 and SOC 2. A certificate only comes from an assessor.

Plugin-owned: this page ships inside the Business plugin and changes with it. The business's own register of what is stored where lives in its brain (§ 4).

## 1. Never in git

- Customer, contact and order records never go in a git repo, private or not: no CSV or spreadsheet exports, no order lists, no address books, no recordings or transcripts with customers in them.
- What may go in the brain: what a person needs to do the work. A client company's name, a named contact's role, what was agreed, an invoice number, amount and status. Contact details (email, phone, address) live in the CRM or an approved store, and the brain links to them.
- Before every commit, Claude checks the staged files for exports, email addresses in bulk, phone numbers and postal addresses. A match stops the commit.
- **If it lands in git anyway:** stop, tell the owner the same day, and purge it from history (`git filter-repo` on a fresh clone, then a force-push). This is the one case a force-push is allowed, and only on the owner's explicit OK. Then ask GitHub Support to clear cached views and pull-request refs, rotate anything that leaked with it, and log what happened in the brain (§ 6).

## 2. Approved stores

Cloud first: local-only is not the default. Customer data goes in one of these, and only once every condition in § 3 is met for that store.

| Store | Region | DPA | Narrow token | Encryption at rest | Retention |
|---|---|---|---|---|---|
| **Cloudflare R2** | A bucket created in the `eu` jurisdiction (`--jurisdiction eu`). There is no UK jurisdiction; the EU is adequate under UK GDPR. A bucket's jurisdiction is fixed at creation: an existing non-jurisdiction bucket cannot be moved, only recreated in `eu` and copied across | Cloudflare's DPA is incorporated by reference into its self-serve and enterprise agreements: nothing to sign. Record the version and date | An R2 API token with **Object Read & Write** scoped to that one bucket, held in the venture's environment secrets | AES-256, always on | A lifecycle rule that deletes objects past the retention period |
| **Google Drive** | Admin console › Data › Compliance › **Data regions** › Data at rest › **Europe**. Needs **Business Standard or higher**: Business Starter has no data regions, so Drive does not qualify on Starter. No UK option | Google's Cloud Data Processing Addendum: a super admin accepts it once at Account › Account settings › Legal and compliance (Google says accepting is harmless if it is already incorporated) | A Shared Drive for the venture on that venture's own Google account, shared with named people only, never "anyone with the link". A Drive scope on a login is account-wide, so the account itself must belong to that venture alone | On by default | A dated folder per year and a calendar reminder to delete past the period |

Anything else (a new store, a shop platform's own export area, a CRM) needs the same five checks before customer data goes in, and a row in § 4.

## 3. The conditions, every time

1. **Region:** stored in the EU or UK, set in the store's own settings, not assumed.
2. **DPA:** a data processing agreement with the provider is in place (signed, accepted or incorporated by reference), with its version and date in the register.
3. **Narrow, per-venture token:** one token per store per venture, scoped to that venture's bucket or drive only, in the environment's secrets. Never shared across ventures, never in a repo or chat.
4. **Encryption at rest:** confirmed from the provider's own docs.
5. **A set retention period:** orders and invoices **6 years** from the end of the financial year they fall in (HMRC: VAT and company tax records). Every other kind gets its own written period before it is stored; leads and marketing contacts are deleted or reviewed once there is no contact for 2 years unless the owner sets another period. Delete on schedule and log the deletion.
6. **A manifest:** § 4.

## 4. The register (manifest)

Keep `wiki/customer-data-register.md` in the business brain. One row per store: what is stored (kinds of data, never the data itself), why (lawful basis), store and region, DPA version and date, token name, retention period, who has access, last access review. Claude adds or updates the row whenever it puts a new kind of customer data somewhere, and checks the register before answering any request to find, export or delete a person's data.

## 5. Working with the data

- Pull exports straight into the approved store. A copy that passes through Downloads or the Desktop is deleted the same day.
- Read data in place for the job at hand; don't paste customer lists into chats, prompts or docs.
- Two-step sign-in on every account that can reach a store; review who has access each quarter (the Foundation weekly check suggests it).
- A person asking for their data (a subject access request) gets an answer within one month; an erasure request deletes everything except records the law says to keep (orders and invoices for their 6 years), and the register says which.

## 6. If something goes wrong

A personal data breach (data in the wrong place, a leaked token, a lost device with data on it) goes to the owner at once. If it risks people's rights, it is reported to the ICO within 72 hours. Write down what happened, what data, how many people and what was done, even if it is not reported.
