# Cold email: who you may write to, and how to stay out of spam

Claude follows this page whenever it drafts, plans or schedules email to people who never asked to hear from you: a prospecting list, a "can we help?" note to a company you found online, a re-engagement send to an old list. It is UK law plus Google's own sender rules, kept short. It is practical guidance, not legal advice: if a campaign is large or the list is unusual, check with the ICO's guidance or a solicitor first.

Plugin-owned: the weekly check replaces this file with the plugin's current copy. Your own rules go in your brain, not here.

## 1. Who may get a cold email (PECR, UK)

| Recipient | Cold email allowed? | What to do |
|---|---|---|
| Limited company, LLP, Scottish partnership, government body, at a work address | **Yes**, no prior consent needed | Say who you are, give a working opt-out, honour it |
| Sole trader or ordinary partnership (England, Wales, Northern Ireland) | **No**, not without their consent or the soft opt-in | Use a postcard, LinkedIn, or a phone call screened against TPS/CTPS first |
| Not sure which | Treat as a sole trader | Check Companies House: an email address alone can't tell you |

- **The soft opt-in** covers people whose details you got during a sale or a negotiation, for similar products of your own, when you offered an opt-out at the time and in every message since. It almost never covers a cold prospect.
- **UK GDPR still applies** to the named person at a company: your lawful basis is usually legitimate interests, your privacy notice should say you use public sources (Companies House, LinkedIn, company websites), and an objection means stop.
- **Fines** under the Data (Use and Access) Act 2025 reach £17.5m or 4% of global turnover, the same as UK GDPR.
- **Keep the proof:** record each prospect's company type and where you found them, next to the contact in your CRM.

## 2. Every cold email

1. Says who you are and how to reach you (your signature does this).
2. Carries a working opt-out: a one-line "reply STOP" at minimum; better, a personal unsubscribe link plus the `List-Unsubscribe` and `List-Unsubscribe-Post` headers (RFC 8058 one-click, the only kind Google counts as one-click).
3. Is honoured within **48 hours** of an opt-out (Google's limit) and never sent again: mark the contact "do not contact" in the CRM the moment they ask.
4. Is written to one person about their business, not a blast. Personalised mail is lower risk, not no risk.

## 3. Your domain first

- Before any outreach: **SPF, DKIM and DMARC** on your sending domain (DMARC `p=none` is Google's minimum; aim for `p=quarantine` or `p=reject` once mail is clean), plus TLS and a valid reverse DNS record (Google Workspace and Microsoft 365 handle the last two).
- **Spam complaints under 0.1%, never near 0.3%.** 0.3% is Google's hard line; above it you lose their help. Google Postmaster Tools shows the rate, but stays blank at low volume: a blank is not a zero.
- **Bounces:** a hard bounce rate creeping up means the list is stale. Stop and clean it before the next send.
- **Transactional senders are not outreach tools.** Services built for receipts and alerts (for example Cloudflare Email Sending) forbid marketing mail. Don't route cold email through them.

## 4. Ramp slowly

From your normal work inbox, weekdays only, sends spread across working hours, never in a burst:

| Week | Cold emails a day |
|---|---|
| 1 | 10 |
| 2 | 20 |
| 3 | 30 |
| 4 | 40 |
| After | 50, the cap for one work inbox |

- **Step up only** after a week with bounces under 2% and no complaints.
- **Stop at once** on bounces over 3% in a week, any spam complaint signal, any sending block from your provider (a "sending limit" error, or a 4.7.x rate-limit bounce), or 3 or more opt-outs in a week. Pause, clean the list, drop back one step.
- **A person approves each day's batch** while cold mail goes from the inbox you also use for clients and invoices. Claude researches and writes the drafts; you press send, or approve the batch.
- **Past 50 a day,** don't push one inbox harder. Use a sending subdomain (for example `outreach.yourdomain.co.uk`) with 2 or 3 inboxes, each warmed for at least 2 weeks (4 to 6 for full volume) before any cold send, at 30 to 40 a day each. Start warming once your main inbox averages 30 a day, because warm-up is slow. Your provider's hard limits (Google Workspace: 2,000 messages and 2,000 unique outside recipients a day) are far above this: the cap is about reputation, not the ceiling.

## 5. What Claude does

- Drafts cold email only to recipients that pass section 1, and marks the company type it checked.
- Adds the opt-out and your signature to every draft, and leaves drafts unsent unless you have set up approved sending.
- Counts the day's cold sends against the ladder, and stops and tells you when a stop rule in section 4 trips.
- Never sends from a transactional service, never buys or scrapes personal email lists for individuals, and never hides who is writing.
