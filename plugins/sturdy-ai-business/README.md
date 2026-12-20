# Sturdy Ai · Business

> **In plain words:** For people who run a business and sell to clients. It raises invoices and keeps the register, turns a brief into a priced proposal, writes client reports and prepares you for client calls and their follow-ups, wins back customers who have gone quiet, all kept in your own business brain. It drafts and never sends.

**Tier:** Area · **ID:** `sturdy-ai-business` · **Version:** 0.1.11

## What it does

| Skill | What it does |
|---|---|
| `client-call-brief` | Prepare a one-page brief before a client or prospect call (who they are, history, open items, three questions), then draft the follow-up after it. |
| `client-invoice` | Raise a customer invoice, log it in the invoice register and leave a draft email. |
| `client-proposal` | Turn a client's brief or enquiry into a priced, branded proposal ready to approve. |
| `client-report` | Write a structured report or memo for a client from the brain's notes and research, ready to send. |
| `customer-winback` | Find customers who have gone quiet against their usual rhythm, rank them by value and draft a personal win-back for each. |

**Customer data rule:** every skill here follows [`references/customer-data.md`](references/customer-data.md): customer, contact and order data never goes in git, and lives only in an approved cloud store (Cloudflare R2 in the EU jurisdiction, or Google Drive with the Europe data region) with a DPA, a narrow per-venture token, encryption at rest, a set retention period (6 years for orders) and a register of what is stored where.

**Chrome baseline:** a business on Google Workspace applies [`references/chrome-security-baseline.md`](references/chrome-security-baseline.md) once in the Admin console: Enhanced Safe Browsing, HTTPS-Only with a local-development allowlist, third-party cookies off, ad and metrics features off and a forced relaunch within 7 days, set by hand behind a passkey, never by an admin token in the cloud.

## Needs

- **Required (installs with it):** [Sturdy Ai · Foundation](../sturdy-ai-foundation) (`sturdy-ai-foundation`)
- **Usually installed together:** A Business add-on for your sector (Artist, Self-storage, Chauffeur, Charity, Salon, Legal, Creator or Partner). Many owners also add Sturdy Ai · Personal.

## Install

```bash
claude plugin install sturdy-ai-business@sturdyai-stable --scope project
```

The required plugins above come with it. Then say **"run setup"** if you have not already.

## More

Part of the [Sturdy Ai marketplace](../../README.md). Partners who run the client journey also install Sturdy Ai · Partner from its own private marketplace (`sturdyai/sturdy-ai-partner`, install `sturdy-ai-partner@sturdyai-partner-stable`; licensed partners only, ask team@sturdyai.uk).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
