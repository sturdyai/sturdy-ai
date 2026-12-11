# The Sturdy Ai standard stack

**The one list of tools we recommend for every AIOS.** It is what Sturdy Ai runs on itself, so each tool comes with a reference doc in `os/references/` and setup, `/connect` and the Develop blueprint all point here.

Already run something in a slot (Outlook, HubSpot, Xero)? Keep it: `/connect` wires any tool with an MCP, CLI or API. This list is for the gaps, and for greenfield businesses.

Every tool must be agent-friendly, have a solid API and ideally an official MCP. Routes go **MCP first, CLI for control, API for automation**.

## How to sign up (every tool, every layer)

Follow `accounts-and-sign-in.md`: the **business's own** account on each tool, never a personal or shared one; **Sign in with Google** with that person's work account; a **passkey** where offered, SMS codes off; one person creates the workspace and **invites** colleagues as their own users. Pick the cheapest plan that does the job; any paid plan needs the owner's yes. The client does the sign-ups and card details themselves; Claude never does.

## 1. Core: every business, any sector

| Job | Tool | Sign up | Notes |
|---|---|---|---|
| The AIOS itself | **Claude** (Max per person; weigh Team from about 5 people) | https://claude.com/pricing | Each person's own paid plan on their work email |
| Email, calendar, files, docs | **Google Workspace** | https://workspace.google.com | On the company domain; one user per person, shared inboxes as Groups. Everything else signs in with it |
| Code and the AIOS repos | **GitHub** (free organisation) | https://github.com/signup | One org per company; each person a member on their own login |
| Domain, DNS, website, file storage | **Cloudflare** | https://dash.cloudflare.com/sign-up | Move the domain to Cloudflare Registrar where possible (at-cost renewals, DNS and site in one place); `.uk` moves by IPS tag: https://developers.cloudflare.com/registrar/get-started/transfer-uk-domain/ . Sites on Pages, big files in R2 |
| Taking payments, invoices | **Stripe** | https://dashboard.stripe.com/register | Only if the business takes card payments or sends invoices |
| Browser | **Chrome + Claude in Chrome** | https://www.google.com/chrome/ | One profile per identity (`accounts-and-sign-in.md` § 0) |

## 2. B2B layer: you sell to other businesses

| Job | Tool | Sign up |
|---|---|---|
| CRM | **Attio** | https://attio.com |
| Meeting notes | **Granola** | https://www.granola.ai |
| Bookings | **Cal.com** | https://cal.com/signup |
| Prospecting lists *(when outbound is in scope)* | **Clay** | https://www.clay.com |

## 3. B2C layer: you sell to the public (starter, refine with real clients)

| Job | Tool | Sign up |
|---|---|---|
| Online shop | **Shopify** (payments built in) | https://www.shopify.com/uk |
| Appointments *(services, not products)* | **Cal.com**, or the sector's own booking system (vertical plugin) | https://cal.com/signup |
| Email and SMS marketing | **Klaviyo** (official MCP) | https://www.klaviyo.com |
| Reviews and local search | **Google Business Profile** | https://business.google.com |

## 4. Build add-ons: only when a build in the blueprint needs them

| Build | Tools |
|---|---|
| Voice agent on a phone line | **ElevenLabs** (https://elevenlabs.io) + **Twilio** (https://www.twilio.com) |
| Avatar or explainer video | **HeyGen** (https://www.heygen.com) |
| Web scraping and research | **Apify** (https://apify.com) |

## 5. Vertical add-ons

Each sector plugin lists its own extra tools in its README's **Needs** section (for example self-storage: the site's storage management software). Setup Step 8d adds them to the plan. A sector plugin never repeats the core or the layers above.

## 6. Personal stack: each person's own AIOS (starter, refine with real clients)

| Job | Tool |
|---|---|
| Identity | A personal **Google account** with a passkey (g.co/passkeys), never the work one |
| The AIOS | **Claude**: the same account and plan as work; the personal AIOS is its own repo and project |
| Repos | A personal **GitHub** account (the same login they use in the company org) |
| Passwords, codes, passkeys | **Apple Passwords** (or one password manager) |
| Browser | A **Personal** Chrome profile |

## 7. Work layer: someone with an employer (with the Work plugin)

Your own career notes only. Employer data never enters your accounts (the `employer-data-guard` skill stops it).

| Job | Tool |
|---|---|
| Wins log, one-to-ones, promotion case | A **work brain** inside your personal AIOS (Sturdy Ai · Work plugin) |
| Browser | An **employer Chrome profile**, signed in only to the employer's account |
| Work tools and Claude for work data | **Whatever the employer provides**, on the employer's account. Never sign up to work tools personally, and never connect work email or files to your personal Claude unless the employer says you may |

## Using it

- **Before the Develop meeting** the client works through *Get your accounts ready* (https://claude.ai/artifact/5mpphhC8UXRvwXuZQNXKZD): accounts, billing, passkeys and 2FA only. No connecting yet.
- **The Develop blueprint** lists, per build, which tools from this page it needs and on whose account.
- **Setup Step 6** connects them, and logs each one in `os/connections.md`.

## How it stays current

Sturdy Ai's weekly AI Watch flags any tool here that a newer one beats or that another tool now covers (fewer tools wins). The change lands once, on this page in Foundation, and reaches every client through plugin auto-update. Your weekly AIOS check then flags anything in `os/connections.md` that is no longer on the list; nothing is switched without your yes.

**Last reviewed: 11 December 2026.**
