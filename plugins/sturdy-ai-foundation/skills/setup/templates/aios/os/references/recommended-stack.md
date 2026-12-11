# The Sturdy Ai standard stack

## Why these tools

**AI-first, agentic and automation-friendly, always the most capable tools available.** Every tool here is one Claude can drive directly (an official MCP first, then a CLI, then an API) and is built by a company heading the same way we are. You inherit that: your business runs on tools your AIOS can operate today and that keep getting better at it.

**The test for joining the stack or leaving the Watchlist:** Claude can drive it by MCP, CLI or API; it is built for agents and automation, not just people clicking; and Sturdy Ai runs it every day. A tool you already use only has to pass the first part. Routes go **MCP first, CLI for control, API for automation**.

**The one list of tools we recommend for every AIOS**, in the same layers as the plugins: Core, Business, Personal, Work, plus build and sector add-ons. It is what Sturdy Ai runs on itself, so most tools already have a reference doc in `os/references/`. Setup, `/connect` and the Develop blueprint all point here.

**Only tools Sturdy Ai uses every day go on this list.** Tools we rate but don't run yet sit on the Watchlist (§ 7) until they are proven.

**Already on something else?** A tool stays only if Claude can reach it by **API, CLI or MCP**: `/connect` wires it. If it can't (an old custom-built CRM, a desktop-only app, a spreadsheet doing a tool's job), Claude moves it to the tool here during the Develop week, working in your own Claude and your own accounts: export the data, import it, check it with you, then switch the old one off once you're happy. Driving an old tool through the browser is a last resort, not a plan. The Develop blueprint prices any move. The last column of each table says what usually happens.

## How to sign up (every tool, every layer)

Follow `accounts-and-sign-in.md`: the **business's own** account on each tool, never a personal or shared one; **Sign in with Google** with that person's work account; a **passkey** where offered, SMS codes off; one person creates the workspace and **invites** colleagues as their own users. Pick the cheapest plan that does the job; any paid plan needs the owner's yes. The client does the sign-ups and card details themselves; Claude never does.

## 1. Core: every AIOS (Foundation)

| Job | Tool | Sign up | Notes | Already on something else? |
|---|---|---|---|---|
| The AIOS itself | **Claude** (Max per person; weigh Team from about 5 people) | https://claude.com/pricing | Each person's own paid plan on their work email | Required. A personal or shared Claude account gets a fresh one on the work email |
| Email, calendar, files, docs | **Google Workspace** | https://workspace.google.com | On the company domain; one user per person, shared inboxes as Groups. Everything else signs in with it | Microsoft 365: keep it. Personal Gmail or a web host's mailbox: move to Workspace |
| Code and the AIOS repos | **GitHub** (free organisation) | https://github.com/signup | One org per company; each person a member on their own login | Required |
| Domain, DNS, website, file storage | **Cloudflare** | https://dash.cloudflare.com/sign-up | Move the domain to Cloudflare Registrar where possible (at-cost renewals, DNS and site in one place); `.uk` moves by IPS tag: https://developers.cloudflare.com/registrar/get-started/transfer-uk-domain/ . Sites on Pages, big files in R2 | A working site elsewhere stays; we move the domain and DNS when it suits you, and the site only if we rebuild it |
| Browser | **Chrome + Claude in Chrome** | https://www.google.com/chrome/ | One profile per identity (`accounts-and-sign-in.md` § 0) | Required for Claude to work in your browser |

## 2. Business: every company AIOS (Business plugin)

| Job | Tool | Sign up | Already on something else? |
|---|---|---|---|
| CRM | **Attio** | https://attio.com | HubSpot, Pipedrive or similar with an API: keep. A spreadsheet or no CRM: Attio, imported in the Develop week |
| Meeting notes | **Granola** | https://www.granola.ai | Another notetaker with an API or MCP: keep. None: Granola |
| Bookings | **Cal.com** | https://cal.com/signup | Calendly or a sector booking system with an API: keep |

## 3. Build add-ons: only when a build in the blueprint needs them

| Build | Tools |
|---|---|
| Voice agent on a phone line | **ElevenLabs** (https://elevenlabs.io) + **Twilio** (https://www.twilio.com) |
| Avatar or explainer video | **HeyGen** (https://www.heygen.com) |
| Web scraping and research | **Apify** (https://apify.com) |
| Prospecting lists for outbound | **Clay** (https://www.clay.com) |

## 4. Vertical add-ons

Each sector plugin lists its own extra tools in its README's **Needs** section (for example self-storage: the site's storage management software). Setup Step 8d adds them to the plan. A sector plugin never repeats Core or Business.

## 5. Personal: each person's own AIOS (Personal plugin; starter, refine with real clients)

| Job | Tool |
|---|---|
| Identity | A personal **Google account** with a passkey (g.co/passkeys), never the work one |
| The AIOS | **Claude**: the same account and plan as work; the personal AIOS is its own repo and project |
| Repos | A personal **GitHub** account (the same login they use in the company org) |
| Passwords, codes, passkeys | **Apple Passwords** (or one password manager) |
| Browser | A **Personal** Chrome profile |

## 6. Work: someone with an employer (Work plugin)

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

## 7. Watchlist: not in the stack yet

We are always looking for the most capable agentic tools. These pass the first two parts of the test but we don't run them every day yet, so they are offered only when a client fits and you agree, and they join the stack once proven.

| Tool | Instead of | When |
|---|---|---|
| **Lightfield** (agentic CRM) | Attio | Bigger clients with the budget, who want the CRM to do the follow-up work itself |
| **Stripe** (card payments, invoices, pay links) | Bank transfer | Connected at Sturdy Ai but not yet taking payments; offered when a client wants card payments |
| **Shopify** (shop, payments built in) | — | Selling products to the public online |
| **Klaviyo** (email and SMS marketing, official MCP) | — | Selling to the public with a mailing list |
| **Google Business Profile** (reviews, local search) | — | Local businesses that win on reviews |

## How it stays current

Sturdy Ai's weekly AI Watch flags any tool here that a newer one beats or that another tool now covers (fewer tools wins), and any Watchlist tool now ready to join. The change lands once, on this page in Foundation, and reaches every client through plugin auto-update. Your weekly AIOS check then flags anything in `os/connections.md` that is no longer on the list; nothing is switched without your yes.

**Last reviewed: 11 December 2026.**
