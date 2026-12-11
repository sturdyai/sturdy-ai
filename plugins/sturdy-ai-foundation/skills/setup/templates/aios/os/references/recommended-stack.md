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

**The one list of tools we recommend for every AIOS**, in the same layers as the plugins: Core, Business, Personal, Work, plus build and sector add-ons. It is what Sturdy Ai runs on itself, so most tools already have a reference doc in `os/references/`. Setup, `/connect` and the Develop blueprint all point here.

**Only tools Sturdy Ai uses every day go on this list.** Tools we rate but don't run yet sit on the Watchlist (§ 7) until they are proven.

**Already on something else?** A tool stays only if Claude can reach it by **API, CLI or MCP**: `/connect` wires it. If it can't (an old custom-built CRM, a desktop-only app, a spreadsheet doing a tool's job), Claude moves it to the tool here during the Develop week, working in your own Claude and your own accounts: export the data, import it, check it with you, then switch the old one off once you're happy. Driving an old tool through the browser is a last resort, not a plan. The Develop blueprint prices any move. The last column of each table says what usually happens.

## Adding a tool to Claude: the one rule

**In plain words:** a **marketplace** is the app store, a **plugin** is the app (skills that teach Claude the tool, and usually a connector inside), and a **connector** is the sign-in that lets Claude reach your account on that tool. Anthropic runs one vetted app store. claude.ai shows it on **Customize › Plugins** (the "Directory"); Claude Code on the Mac calls it `claude-plugins-official`. Same store, two doors.

1. **Anthropic's store first.** If the tool's maker has its full plugin there, install it from there: Anthropic reviews every version and it updates itself.
2. **The maker's own repo only when Anthropic's store has none, or only a cut-down one.** Add that repo as a marketplace (claude.ai: Customize › Plugins › Add › Add marketplace; Mac: `claude plugin marketplace add <owner/repo>`), then install. It doesn't update itself on claude.ai (Sync automatically needs the Claude GitHub App on the maker's repo), so tap ⋯ › **Check for updates** weekly; on the Mac turn its auto-update on, and the weekly AIOS check updates it too.
3. **Official only.** Published by the maker or by Anthropic. A community plugin or marketplace only if the owner approves that one by name: record it under "Approved third-party plugins" in `os/connections.md` (source, licence, date).
4. **One copy of each connector.** When a plugin brings a connector, it replaces any standalone connector for that tool: remove the other one. Never run two versions of the same tool's connector.
5. **Install once, on the claude.ai account.** That one install covers chat, Cowork, cloud sessions **and** the desktop app's Code tab: the desktop app downloads every account plugin (at start and every 20 minutes) and hands them to each new Code tab session, and where the Mac also has a copy of the same plugin it uses the account copy (the desktop app's own log, checked on a Mac 11 December 2026). So updates reach the Code tab through the account (Sync automatically, or ⋯ › Check for updates), not the Mac's auto-update. A Mac install at user scope is only for a plugin claude.ai can't take (rule 6) or for Claude Code in a terminal that isn't signed in with the Claude account (there `claude plugin list` says "sync is off in this shell": that is the terminal, not the Code tab). Sturdy Ai's own packs still go in at project scope too (setup does it), for the terminal.
   **Where to press Add for the account:** the **Plugins** page (or **Connectors** for a connector or custom connector), in the Claude desktop app or on claude.ai. They are the same account list and both sync, so add each item once, in one of them.
   - **Prefer the desktop app.** It shows the new item straight away, with no restart.
   - **Added it on claude.ai?** The desktop app picks it up within about 20 minutes, or at once if you quit and reopen it. Until then it still shows an **Add** button for it; don't press it, because that risks a second copy.
   - **Then open a new Code tab session.** A session that was already open may not show it.
   - **Never "Install locally"** (or any install that lives in one app on one Mac) for an account tool: it stays on that Mac and nothing else gets it.
6. **Too big for claude.ai?** claude.ai takes plugins up to 200 MB. A bigger one (HyperFrames, 324 MB) is Claude Code on the Mac only.
7. **Sign the connector in with the business's own account** on that tool, never a personal or shared one (`accounts-and-sign-in.md`). Grant the least that does the job; the table says where a sign-in screen needs a choice.
8. **Every stack tool gets all three routes:** MCP (the plugin's connector, or a Directory connector when the plugin has none), CLI and API. `/connect` wires and tests each one.

Skip a plugin that is nothing but an MCP duplicating a connector or CLI already on. Checked 11 December 2026:

| Tool | Plugin (maker's repo) | claude.ai (also the Code tab) | Claude Code in a terminal | Connector | Notes |
|---|---|---|---|---|---|
| Cloudflare | **Cloudflare** (`cloudflare/skills`) | Store: Customize › Plugins | `cloudflare@claude-plugins-official` | Brings `mcp.cloudflare.com`: remove the separate Cloudflare Developer Platform connector | At sign-in: Full access, **API Tokens: Write off** |
| Apify | **Apify** (`apify/apify-claude-code-plugin`) | Store | Not in `claude-plugins-official`: `claude plugin marketplace add apify/apify-claude-code-plugin`, then `apify@apify`, auto-update on | Brings `mcp.apify.com`: remove a standalone Apify connector | |
| Twilio | **twilio-developer-kit** (`twilio/ai`) | Store | `twilio-developer-kit@claude-plugins-official` | Docs MCP only; account work runs by CLI and API | With a voice build |
| Clay | **Clay** (`clay-run/agent-plugins`) | Store | `clay@claude-plugins-official`, not the `clay-run` marketplace | None in the plugin (it drives the `clay` CLI): keep the Directory Clay connector for the MCP route | |
| HeyGen | **HyperFrames** (`heygen-com/hyperframes`) | No: over 200 MB | `hyperframes@claude-plugins-official` | None | Video work only |
| ElevenLabs | **ElevenLabs** (`elevenlabs/plugin`) | Add marketplace `elevenlabs/plugin`; ⋯ › Check for updates weekly | `claude plugin marketplace add elevenlabs/plugin`, then `elevenlabs@elevenlabs`, auto-update on | Brings the full `/v1/mcp` (creative tools too): remove the Directory ElevenLabs connector, which is agents-only (`/v1/mcp-claude-marketplace`) | The one tool on rule 2 for both surfaces. Its MCP is hosted and always current; only the skills go stale |
| GitHub | Store plugin is an MCP only | Skip | Skip | | The `gh` CLI covers it |
| Stripe | **Stripe** (store) | Watchlist (§ 7) | Watchlist | Replaces the Stripe connector when installed | Install when Stripe joins the stack |
| Google Workspace, Attio, Granola | None yet | | | Directory connector | Connector plus CLI; AI Watch flags a new plugin |
| Cal.com | None yet | | | **Custom connector** (vendor's own, not in the Directory): Customize › Connectors › Add custom connector, name `Cal.com`, URL `https://mcp.cal.com/mcp`, then sign in to the business's Cal.com account | Official Cal.com MCP (https://cal.com/blog/how-to-connect-calcom-to-claude-using-mcp; docs https://cal.com/docs/mcp-server). Add once on the account; Mac and cloud get it too. CLI stays the route for known jobs |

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
| Bookings | **Cal.com** | Gold (MCP, CLI, API) | https://cal.com/signup | Calendly or a sector booking system with an API: keep |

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
