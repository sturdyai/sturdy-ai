# The Sturdy Ai standard stack

## Why these tools

**AI-first, agentic and automation-friendly, always the most capable tools available.** Every tool here is one Claude can drive directly, ideally by all three routes (MCP, CLI and API), and is built by a company heading the same way we are. You inherit that: your business runs on tools your AIOS can operate today and that keep getting better at it.

**The test for joining the stack or leaving the Watchlist:** Silver grade or better (below), Gold preferred; built for agents and automation, not just people clicking; and Sturdy Ai runs it every day. A tool you already use only has to reach Bronze.

**Grades: how Claude reaches each tool.** The goal is all three routes, so one failing never stops the job.
- **Gold:** MCP, CLI and API. Between two rivals, Gold wins.
- **Silver:** two of the three. Fine in the stack; we move to a Gold rival once it is proven.
- **Bronze:** API only. Kept if a client already has it; never a new pick.
- **Out:** no API, CLI or MCP. Claude migrates it in the Develop week.

**Which route Claude uses** (the same rule as `/connect`): anything repeated or unattended runs a **script** saved in the repo that returns only what the job needs; a known job in Claude Code (Mac, cloud, phone or web) uses a **CLI** Claude knows well, output filtered; exploring, one-offs and plain Chat (claude.ai or the apps outside Claude Code) use the **MCP**. If a route fails, Claude takes the next, then Claude in Chrome, then computer use as the very last resort. That is why Gold matters: every job and every surface has its best route.

**Vendor plugins: install the maker's own, official only.** If a stack tool's maker publishes an official Claude plugin, install it for every tool you use. Official means published by the maker or by Anthropic (the Anthropic Directory); never a community plugin or marketplace, unless the owner approves that one by name (record it under "Approved third-party plugins" in `os/connections.md`, with its source and licence; nothing else unofficial goes on). Install it in **both** places, because they don't share: on the **claude.ai account** (Customize › Plugins, or Add marketplace for one hosted on GitHub), which covers the Claude app's chat (Cowork is part of chat since September 2026) and cloud sessions; and in **Claude Code on the Mac** (`claude plugin install <plugin>@<marketplace>`; user scope for a vendor plugin, project scope for a Sturdy Ai pack). Anthropic's docs sync claude.ai plugins only to chat, cloud sessions and a Terminal Claude Code signed in with the Claude account, not to the desktop app's Code tab (confirmed on a Mac, 11 December 2026), so setup installs on both. Skip a plugin only when it is nothing but an MCP that duplicates a connector or CLI already on. Checked 11 December 2026:

| Tool | Official plugin | Do |
|---|---|---|
| Cloudflare | **Cloudflare** (Anthropic Directory) | Install |
| Apify | **Apify** (Anthropic Directory) | Install |
| Twilio | **twilio-developer-kit** (Anthropic Directory) | Install with a voice build |
| ElevenLabs | **ElevenLabs** (marketplace `elevenlabs/plugin`): skills plus the full ElevenLabs MCP, creative tools included | Install. It replaces a custom ElevenLabs connector; never run both. The Directory's ElevenLabs entry is agents-only (79 tools), so use the marketplace one. On claude.ai it can't **Sync automatically** (that needs the Claude GitHub App on ElevenLabs' repo), so tap ⋯ › **Check for updates** weekly; its MCP is hosted and always current, only the skills go stale |
| HeyGen | **HyperFrames** (in `claude-plugins-official`, from HeyGen's repo) for video compositions | Install for video work, from Anthropic's marketplace so it updates itself. Claude Code only: over claude.ai's 200 MB plugin limit |
| Clay | **Clay** (in `claude-plugins-official`, from Clay's repo) | Install from Anthropic's marketplace so it updates itself, not from `clay-run/agent-plugins` |
| GitHub | Directory plugin is an MCP only | Skip: the `gh` CLI covers it |
| Stripe | Directory plugin: developer skills and an MCP | Watchlist (§ 7); install when Stripe joins, in place of the connector |
| Google Workspace, Attio, Granola, Cal.com | None yet | Use the connector and CLI; AI Watch flags a new one |

**The one list of tools we recommend for every AIOS**, in the same layers as the plugins: Core, Business, Personal, Work, plus build and sector add-ons. It is what Sturdy Ai runs on itself, so most tools already have a reference doc in `os/references/`. Setup, `/connect` and the Develop blueprint all point here.

**Only tools Sturdy Ai uses every day go on this list.** Tools we rate but don't run yet sit on the Watchlist (§ 7) until they are proven.

**Already on something else?** A tool stays only if Claude can reach it by **API, CLI or MCP**: `/connect` wires it. If it can't (an old custom-built CRM, a desktop-only app, a spreadsheet doing a tool's job), Claude moves it to the tool here during the Develop week, working in your own Claude and your own accounts: export the data, import it, check it with you, then switch the old one off once you're happy. Driving an old tool through the browser is a last resort, not a plan. The Develop blueprint prices any move. The last column of each table says what usually happens.

## How to sign up (every tool, every layer)

Follow `accounts-and-sign-in.md`: the **business's own** account on each tool, never a personal or shared one; **Sign in with Google** with that person's work account; a **passkey** where offered, SMS codes off; one person creates the workspace and **invites** colleagues as their own users. Pick the cheapest plan that does the job; any paid plan needs the owner's yes. The client does the sign-ups and card details themselves; Claude never does.

## 1. Core: every AIOS (Foundation)

| Job | Tool | Grade | Sign up | Notes | Already on something else? |
|---|---|---|---|---|---|
| The AIOS itself | **Claude** (Max per person; weigh Team from about 5 people) | n/a (it is the AIOS) | https://claude.com/pricing | Each person's own paid plan on their work email | Required. A personal or shared Claude account gets a fresh one on the work email |
| Email, calendar, files, docs | **Google Workspace** | Gold | https://workspace.google.com | On the company domain; one user per person, shared inboxes as Groups. Everything else signs in with it | Microsoft 365: keep it. Personal Gmail or a web host's mailbox: move to Workspace |
| Code and the AIOS repos | **GitHub** (free organisation) | Gold | https://github.com/signup | One org per company; each person a member on their own login | Required |
| Domain, DNS, website, file storage | **Cloudflare** | Gold | https://dash.cloudflare.com/sign-up | Move the domain to Cloudflare Registrar where possible (at-cost renewals, DNS and site in one place); `.uk` moves by IPS tag: https://developers.cloudflare.com/registrar/get-started/transfer-uk-domain/ . Sites on Pages, big files in R2 | A working site elsewhere stays; we move the domain and DNS when it suits you, and the site only if we rebuild it |
| Browser | **Chrome + Claude in Chrome** | n/a | https://www.google.com/chrome/ | One profile per identity (`accounts-and-sign-in.md` § 0) | Required for Claude to work in your browser |

## 2. Business: every company AIOS (Business plugin)

| Job | Tool | Grade | Sign up | Already on something else? |
|---|---|---|---|---|
| CRM | **Attio** | Silver (MCP, API) | https://attio.com | HubSpot, Pipedrive or similar with an API: keep. A spreadsheet or no CRM: Attio, imported in the Develop week |
| Meeting notes | **Granola** | Silver (MCP, API) | https://www.granola.ai | Another notetaker with an API or MCP: keep. None: Granola |
| Bookings | **Cal.com** | Silver (CLI, API) | https://cal.com/signup | Calendly or a sector booking system with an API: keep |

## 3. Build add-ons: only when a build in the blueprint needs them

| Build | Tools | Grade |
|---|---|---|
| Voice agent on a phone line | **ElevenLabs** (https://elevenlabs.io) + **Twilio** (https://www.twilio.com) | ElevenLabs Gold; Twilio Silver (CLI, API) |
| Avatar or explainer video | **HeyGen** (https://www.heygen.com) | Silver (CLI, API) |
| Web scraping and research | **Apify** (https://apify.com) | Gold |
| Prospecting lists for outbound | **Clay** (https://www.clay.com) | Gold |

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

We are always looking for the most capable agentic tools. They pass the route test but we don't run them every day yet, so they are offered only when a client fits and you agree, and they join the stack once proven.

| Tool | Grade | Instead of | When |
|---|---|---|---|
| **Lightfield** (agentic CRM) | API; MCP and CLI to check | Attio | Bigger clients with the budget, who want the CRM to do the follow-up work itself |
| **Stripe** (card payments, invoices, pay links) | Gold | Bank transfer | Connected at Sturdy Ai but not yet taking payments; offered when a client wants card payments |
| **Shopify** (shop, payments built in) | Silver (CLI, API); MCP to check | — | Selling products to the public online |
| **Klaviyo** (email and SMS marketing, official MCP) | Silver (MCP, API) | — | Selling to the public with a mailing list |
| **Google Business Profile** (reviews, local search) | Bronze (API) | — | Local businesses that win on reviews |

## How it stays current

Sturdy Ai's weekly AI Watch flags any tool here that a newer one beats or that another tool now covers (fewer tools wins), any grade change (a vendor adds or drops an MCP, CLI or API), and any Watchlist tool now ready to join. The change lands once, on this page in Foundation, and reaches every client through plugin auto-update. Your weekly AIOS check then flags anything in `os/connections.md` that is no longer on the list; nothing is switched without your yes.

**Last reviewed: 11 December 2026.**
