---
name: connect
description: Use to wire tools into the AIOS: the guided wizard ("connect my tools", "wire up my stack", "connect my connectors") or a single tool ("connect X", "add an API / CLI / MCP", or a docs URL), or tool to tool once they are connected ("wire my tools together", "connect Granola to Attio", "sync my CRM with my email"). Researches the official docs for new tools, picks the route by the integration rule (known jobs by script or CLI, exploring by MCP, plain Chat MCP only), walks the key flow, verifies with a read-only call, and registers the tool in os/connections.md.
---

## What this skill does

Three modes, one skill — built so a **non-technical person can wire up their whole stack themselves**:

- **Wizard mode** (no specific tool — "set me up", "connect my tools") → shows a tick-box list of connectors, then walks them through each one, one at a time: get the key → paste it → Claude writes `.env`, runs the auth, **verifies it works**, flips `os/connections.md` to ✓.
- **Tool-to-tool mode** (after the wizard, or "wire my tools together") → connects the tools to each other (meeting notes into the CRM, email and calendar into the CRM, the calendar into the note-taker), native integrations first, so the stack syncs itself without anyone asking Claude. See Step W3.
- **Single-tool mode** ("connect Stripe", or a docs URL) → wires that one tool. If it's **new** (no reference doc yet), Claude researches the official docs, writes the reference doc, then continues the same auth flow.

The human only ever does the one thing they must — log into *their own* account and create a key. Claude owns everything technical: where the key goes, formatting, auth, verification, and fixing errors. That division of labour is the whole point.

## The integration rule (the whole point)

**Known jobs by script or CLI, exploring by MCP, and plain Chat is MCP only.** **Connect every route a tool offers** (MCP, CLI and API), not just one: the more routes, the higher its grade and the less a failure stops the job. Route 1 for each job, in this order; the others are fallbacks:

1. **Repeated or runs with nobody there** (scheduled task, webhook, website) → a **script** saved in the repo, written once against the CLI or API, that returns only the fields the job needs. The task runs the script; the model doesn't work it out again each run.
2. **A known job in Claude Code** (any surface: Mac, cloud thread, scheduled task, phone or web all have a shell) **with a CLI the model knows well** (`gh`, `wrangler`, `gws`, `stripe`) → **CLI**, output filtered (`--json`, `jq`) to just those fields. Unfiltered API or CLI output is often bigger than the MCP's, so filter or use the MCP.
3. **Exploring, one-offs and look-ups**, or **plain Chat** (claude.ai, Claude Desktop or the phone app outside Claude Code, which reach tools through connectors only) → **MCP** over OAuth, its tools deferred. The user can reconnect it themselves.
4. **A route fails** → the next route in the register; then **Claude in Chrome** in the Chrome profile for that identity (the person's real Chrome, their own sign-ins; pick the browser and prove the profile with `/sturdy-ai-foundation:browser-pick`); then **computer use** as the very last resort, for a desktop-only app or a screen Chrome can't reach. Say which route was used.

Why (checked 11 Dec 2026): Claude Code's tool search defers MCP tool definitions, loading only names until a tool is used (code.claude.com/docs/en/mcp), so connecting MCPs is nearly free. Replies are not: an MCP reply can run to 25,000 tokens by default and can't be trimmed before Claude reads it. Measured on Attio (five companies): MCP reply about 4,700 characters; raw API 28,400; the same call filtered to name and domain 257.

**Leave connectors and plugins on; context is not the reason to switch them off** (checked 11 Dec 2026). A connected MCP costs only its tool names until used (tool search). An enabled plugin costs its skill descriptions on every turn, but the whole listing is capped at 1% of the context window (code.claude.com/docs/en/skills): Foundation is about 2,200 tokens, Business or a sector plugin 300 to 800. Install plugins per repo (setup does), so each AIOS lists only what it uses. If a skill stops triggering, run `/doctor`: an over-budget listing drops the least-used skills' descriptions first, so trim descriptions or set rarely used skills to name-only.

**Vendor plugins: one rule, in `os/references/recommended-stack.md` § "Adding a tool to Claude" (the table there says each tool's route).** Say it to the owner in plain words: a marketplace is the app store, a plugin is the app (skills, usually with a connector inside), a connector is the sign-in. In order: (1) the maker's full plugin from Anthropic's store (claude.ai Customize › Plugins, the Directory; on the Mac `claude-plugins-official`, the same store): vetted, updates itself; (2) the maker's own repo as a marketplace only when the store has none or only a cut-down one (ElevenLabs everywhere, Apify on the Mac), with weekly ⋯ › Check for updates on claude.ai and auto-update on on the Mac; (3) official only, or one the owner approves by name (record it under "Approved third-party plugins" in `os/connections.md`); (4) never two versions of one tool's connector: a plugin's connector replaces the standalone one, so remove that; (5) install once, on the claude.ai account: that covers chat, cloud sessions and the desktop app's Code tab too (the desktop app hands every account plugin to each new Code tab session and prefers it over a Mac copy; checked on a Mac 11 Dec 2026), so updates come through the account, not the Mac's auto-update. Press Add once, on the Plugins or Connectors page: the desktop app is best (no restart); if added on claude.ai, the desktop app picks it up within about 20 minutes or on a quit and reopen, so never press its stale Add button meanwhile (a second copy); then open a new Code tab session; never "Install locally" for an account tool (that Mac only). A Mac user-scope install is only for (6) or for a terminal Claude Code not signed in with the Claude account; **Claude can't install to the account:** name the plugin or connector and the owner presses **Install** or **Connect** on the Plugins or Connectors page and signs in; Claude never installs a tool plugin locally for them (`claude plugin install` at user scope or Install locally), because that stays on one Mac and never reaches claude.ai or the cloud; (6) over claude.ai's 200 MB limit (HyperFrames) means Mac only; (7) sign the connector in with the business's own account, least access that does the job (Cloudflare: Full access, API Tokens Write off); (8) then wire the CLI and API too, so every stack tool has all three routes. Skip a plugin that is only an MCP duplicating a connector or CLI already on.

**MCP: the connector directory first.** Before adding any MCP, look for the tool in Claude's connector directory (claude.ai → Settings → Connectors → Browse, or the in-app Plugins/Connectors list) and use the official entry. Add a custom connector by URL only when the directory has none, or its version lacks a tool the job needs: say which tool is missing and get the user's OK first. **Search hard before deciding there is none:** the directory is large and official entries are easy to miss. Search by the vendor name, the product name and the job (for example "GitHub", "ElevenLabs", "voice"), look in both lists, and check the vendor's own docs for an official connector. Only when all of those come up empty is it a custom connector. A tool with a CLI may still have an official connector (GitHub does): connect both. Record it in the route cell as `mcp:<server> (directory)` or `mcp:<server> (custom: <reason>)`.

**Add each connector once, on the account.** Connect it at claude.ai/customize/connectors (or Customize → Connectors in the desktop app: the same account and the same list). Adding it in the desktop app needs no restart. Added on claude.ai, it only shows in the desktop app after you quit and reopen it; until then the app still offers **Add**, and pressing it risks a duplicate. It is then available on the web, in the desktop and phone apps, and in Claude Code in the terminal and in cloud sessions when signed in with that Claude account (claude.com/docs/connectors/getting-started, checked 11 Dec 2026). It counts as connected when a read-only call works from a Claude Code session.

**Read the access scope first.** Look for an access scope page in any brain: `ls brains/*/wiki/access-scope.md`. If one exists, its section for this tool (and its **Tool to tool** section, for integrations between tools) is the brief: grant exactly what it lists on each route, no more, and follow its Never list. If the tool has no section, or a job needs more than it lists, say what and why, get the owner's yes, and add or widen that section in the same change. No scope page: work it out as below, and offer to start one (`wiki/access-scope.md` in the brain that holds the company's business) so the next connection has it.

**Least access, set at the start.** Before connecting a tool, list what the solutions being delivered actually need from it (from the access scope, the project plan or the owner's top jobs: which reads, which writes) and grant only that, on every route:
- **MCP:** in Customize → Connectors → the connector → tool permissions (claude.ai or the desktop app, one setting), set each tool: reads the job uses → *Always allow*; writes, sends, posts and deletes the job uses → *Needs approval*; tools no job uses → *Off*. Mirror it in the project's `.claude/settings.json` (`permissions.allow` / `ask` / `deny` with `mcp__<server>__<tool>`) so Claude Code follows the same rules.
- **API key:** pick the narrowest scopes in the vendor's key screen (read-only where the job only reads; one zone, project or workspace, not all). Never a full-access or admin key unless the job cannot work without it, and say why.
- **CLI:** log in with only the scopes the job needs (for example `gh auth login --scopes`, a scoped `wrangler` token, `gws` with the standard scope set, plus an extra only where a job needs it).
**Company accounts, not personal (a B2B deployment).** Where a tool offers an organisation, workspace or team account, the company's tools run in one, in the company's name, owned by the client. Anyone helping (Sturdy Ai included) is invited as a member with the lowest role that does the job, never given a login. If the client's existing account is personal and the tool can convert it, read the vendor's current docs and say what converting changes (login, tokens, billing, plan limits, whether it can be undone) before the owner decides; otherwise they create a new organisation from their own account. Decide this before connecting the tool, so its routes are connected once.

**Personal and workspace keys.** Where a tool issues both: Claude Desktop gets a **personal** key, named "Claude Desktop", over the owner's own data; each tool-to-tool link (Step W3) gets a **workspace** key, named after the tool or scheduled task that uses it, reading only the shared or team space. Tell the owner the rule in one line: only what they file in the shared space syncs to their other tools; their own space stays private.

**APIs on a separate account or balance.** Some tools (often image, video and voice generators) run their API on its own account and credit balance, apart from the plan. Still connect it when the owner agrees: a key named "Claude Desktop", top up only what a batch needs, no auto top-up, every generation needs approval.

**Paid tiers on trial.** If a route needs a paid tier the owner has only on trial, connect it during the trial anyway (reference doc, key-file line, read test), so it is ready if they subscribe. When the trial ends, mark it `paused: plan` in `os/connections.md`; nothing may depend on it, and the free route stays first.

While there, check the tool's two-step sign-in is on (passkey first) and note where its data processing agreement (DPA) lives, per `os/references/security-and-data-hygiene.md` § 1 and § 2.

Record the access granted in the **Permissions** table in `os/connections.md`. When a later solution needs more, widen it then, say what and why, and update the table. Never grant broad access "to save time later".

Why: Claude Code's tool search (on by default) loads only MCP tool names until a tool is used, so MCPs no longer cost context up front. MCP's real limits (often a slice of the API; results vary run to run) are why fixed jobs go to CLI or API. Don't migrate working MCPs to CLI. If a server forces its tools to load up front, set it to stay deferred. One writer per thing: two routes never post, send or edit the same item.

> Override only with a stated reason.

### Which route, where (the rule set on top)

The job picks the route (the integration rule above). **Where Claude is running decides which routes exist.** Check that first, every time:

| Where Claude runs | MCP | CLI | API |
|---|---|---|---|
| **Mac session** (Claude Desktop or Code) | connectors added in Claude Desktop | CLIs installed and logged in on the Mac | keys in the local key file, through a script in the repo |
| **Cloud thread or project** | claude.ai connectors only (`.mcp.json` is not loaded) | only CLIs the environment's setup script installs | the environment's network secrets: the proxy adds the key on the way out, so the session never holds it. A CLI that refuses to start without a key gets a dummy value |
| **Cloud scheduled task** | the connectors the task was given | as a cloud thread | as a cloud thread. Route 1 for anything unattended |
| **Plain Chat** (claude.ai, Claude Desktop or phone app, outside Claude Code) | claude.ai connectors | none (no shell) | none |

Then these rules, in order:

1. **Route 1 not available here?** Use the next route that is, and say so in one line ("Stripe CLI isn't in this environment, used the API").
2. **Reads:** the MCP for a quick look or exploring, the CLI with filtered output for bulk or known reads, a saved script when the same read runs on a schedule.
3. **Writes** (send, post, spend, delete, change): one writer per item. Use the route the job's skill names. A second route asks "OK?" first. Email is drafts only, on every route.
4. **Never fake a route.** No CLI or no MCP exists: the cell says `none`. Don't build a custom tool to fill it.
5. **Cloud parity.** Every route a cloud job needs is set up in that venture's environment: host allowed, secret added, CLI installed by the setup script. The register's **Cloud** column says which routes work there. Install the vendor's official CLI in the setup script and give it a placeholder key (an environment variable such as `STRIPE_API_KEY=sk_live_proxy_injected`); the proxy swaps in the real one. Node CLIs ignore the proxy unless `NODE_USE_ENV_PROXY=1`, so the setup script gives them a one-line wrapper.
6. **One account, one register.** A tool sits in the `os/connections.md` of the repo whose account (key prefix) it uses. Another repo that borrows the account lists it as `uses <repo>'s account` and points there; it doesn't repeat the detail. Tool reference docs live in the same repo as the register row.
7. **Reuse before you add.** Before creating any new API key, account connection, CLI login or MCP connector, check whether one that already exists on that account can do the job, and widen its scope instead. Create something new only when nothing existing can be widened to do it, and say why in one line. One key per platform per caller: if a key already connects that platform to the caller (Claude, or another tool calling it), widen that key's permissions; never create a second. Claude on the Mac and in the cloud is one caller: the cloud secret holds the same key. The owner does the widening in the vendor's screen; Claude never widens its own credential. Google: every `gws` profile carries the same **standard scope set** (`os/references/google-workspace-cli.md`); an extra API such as Places goes only on the profile whose job needs it, on that profile's existing Google Cloud project, never a second project, OAuth client or login.
8. **Checked, not assumed.** A route is ✓ only after a read-only call from that place (Mac or cloud). Status says where and when.
9. **Official connectors only.** Use the connector directory's official entry (from the vendor or Anthropic). A third-party or custom connector only when no official one exists, or the official one lacks a tool a job needs: say which, and get the owner's OK.
10. **A missing tool is a failed route, not a missing capability.** If a route has no tool for the job, or is signed in to the wrong account, treat it as failed and use the next route in the register that has one. A transient error (HTTP 5xx, 429 or a rate limit, a timeout, a dropped connection) is not a failure yet: retry the same call up to three times, waiting about 2, 5 and 15 seconds (longer if the service sends `Retry-After`). Only then move on, and say which route failed and why. A 401, 403 or 404 is not transient, so don't retry it. Before retrying a write, check whether the first attempt went through (a 500 on a merge or send can still have landed), so the job never runs twice. Never tell the owner something can't be done until every route has been tried. Google is the usual case: the claude.ai Gmail, Calendar and Drive connectors cover mail, events and whole files for one account only. Everything else goes to that account's `gws` login (the core scope set covers it):

    | Job | Connector gap | gws route |
    |---|---|---|
    | A person's address, phone or email | no Contacts tool | `gws people people searchContacts --params '{"query":"<name>","readMask":"names,emailAddresses,phoneNumbers,addresses"}'`. Send it once with `"query":""` first: Google warms its cache. No match? Search their emails (`gws gmail users messages list --params '{"userId":"me","q":"<name>"}'`) before saying "not found", because auto-saved "other contacts" aren't in the core scopes |
    | To-dos, forms, Meet records | no tool | `gws tasks`, `gws forms`, `gws meet` |
    | Signatures, forwarding, filters, vacation reply | no settings tools | `gws gmail users settings` |
    | Edit part of a Doc, Sheet or Slide | Drive reads and writes whole files | `gws docs`, `gws sheets`, `gws slides` |
    | Another Google account (personal, a dormant venture) | connectors see one login | that account's `gws` login: its venture's cloud environment, or its Mac profile |
    | GA4, Tag Manager, Search Console | no connector | Google REST with the `gws` login's token, where those scopes are granted |

**Routing rule** (it sits at the top of `os/connections.md`, and you follow it): use the first route. If it fails, or has no tool for the job (rule 10), say which route failed and use the next. Reads may switch after telling the user. Anything that sends, posts, spends, deletes or changes asks "OK?" before a second route. Email is drafts only. Never read a key file. API keys are pasted by the user into the gitignored local key file only.

---

## Wizard mode (the guided multi-tool flow)

Trigger: the user wants to set up connections generally, not name one tool.

### Step W1 — Show the menu
List the connectors as a tick-box menu, split into:
- **Ready now (preinstalled):** every tool that already has a `os/references/{tool}-*.md` doc — these connect instantly, no research needed. Pre-tick the ones their **vertical/stack** needs (e.g. a phone-and-booking business → Twilio, ElevenLabs, Google).
- **Add something else:** anything not in the library → triggers the new-connector research path (Step N below) before connecting.

Ask which they want. Let them tick several; you'll do them one at a time.

### Step W2 — For each ticked tool, run the guided loop (ONE at a time)
0. **Account check, before connecting anything.** Ask: "Do you already have a {tool} account?" If **yes**, carry on. If **no**, give the sign-up link, name the plan to pick (the cheapest that does the job; any paid plan needs their explicit yes), and tell them to sign up with their work Google address and come back. Wait for them to say done. Never sign up for them, and never type a password or card. Record `yes`, `created <date>` or `skipped` in the tool's **Account** cell in `os/connections.md`; a `skipped` tool stays `not connected`.
1. **Tell them where to get the key and what to name it — in plain English.** **Name every key after the platform that uses it**, never after you, your company, the AIOS or the vendor's default name: `Claude Desktop` for every key, whether it goes in the local key file, a CLI or a connector (one name keeps it simple); only a cloud scheduled task's network secret is named after that scheduled task. Tell the owner the exact name to type in the vendor's key-creation box, **and the exact scopes or permissions to tick** (only what the job needs; see Least access). A key already made with the wrong name: rename it in the vendor dashboard if it lets you; otherwise make a new key with the right name, swap it in, then expire the old one. Record each key in the **Key names** table in `os/connections.md` (name only, never the value).  Pull the steps from that tool's reference doc (its `## 🔑 Get your key` block, or the Connection/Auth section). 2–4 numbered steps, no jargon, with the exact settings URL. Example: *"1. Go to elevenlabs.io and sign in. 2. Click your profile → API Keys. 3. Copy the key and paste it here."*
2. **Wait for them to paste the key.** Never ask them to edit files — they paste into chat, you handle the rest.
3. **Claude does the technical part:**
   - Hand the owner the exact `KEY=<value>` line to paste into their own local dotenv file (you cannot read or edit it: the guard blocks it). Never echo a pasted key back.
   - Run the auth / login for the chosen mechanism (`heygen auth status`, `gws auth login`, etc.).
   - **Verify with a read-only call** ("who am I", "list 3"). If it errors, diagnose and fix live — wrong key, missing scope, env not exported — and append the fix to the reference doc.
4. **Do the other routes the tool has.** Repeat 1 to 3 for route 2 and route 3 (MCP, CLI, API: whichever exist; say "no CLI exists" rather than invent one). Each one is verified with its own read-only call.
5. **Confirm:** "✓ {tool} connected on <routes>." Write the `os/connections.md` row as `job | tool | route 1 | route 2 | route 3 | cloud | status | account` (**cloud** = the routes that work in that venture's cloud environment, or `none`), with `mcp:<server> (directory)` or `mcp:<server> (custom: <reason>)`, `cli:<command>`, `api:<script>`, and status `✓ <date>` only when every listed route verified (an MCP only once it is added on claude.ai **and** in Claude Desktop), otherwise `partial: <which route fails>`. Move to the next ticked tool.

### Step W3 — Wire the tools to each other
Once every ticked tool is connected to Claude (or when the owner asks), connect the tools **to each other**, so data moves between them on its own and Claude does not have to be asked each time.

1. **Pick the pairs a job needs.** Go through the access scope page (its *What the system does* list) or the project plan and list only the pairs a job uses: meeting notes → CRM, email and calendar → CRM, calendar → note-taker, repo → web host, and so on. Show the list and ask which to do. Skip pairs no job uses.
2. **Native first.** For each pair, read both vendors' **current** docs for a built-in integration. Order: the tool's own integration → a plain webhook → a Claude scheduled task on a schedule (through the tools' API or MCP) → leave it to Claude on request. No Zapier, Make, n8n or relay service unless nothing else works and the owner agrees.
3. **Say the cost and what it shares before switching anything on:** the plan it needs (some native integrations need a higher tier; any paid upgrade needs the owner's explicit yes), which data moves which way, and who can then see it. A CRM's email sync can copy the whole inbox into the CRM: set its sharing to the narrowest level (private, or metadata only) **before** the first sync, and never sync a mailbox into a workspace that anyone outside the company can see (Sturdy Ai included) without the owner's explicit yes.
4. **The owner flips the switch** in the vendor's own settings (their login). Give the exact path, then prove it with one real item making the trip (a test note reaches the CRM record, a meeting shows on the contact).
5. **One writer per thing.** If a native sync writes a record or field, no scheduled task or Claude job writes the same one.
6. **Record it:** an **Integrations** table in `os/connections.md` (`from → to | what moves | route: native / webhook / routine | plan needed | status ✓ <date>`), and the access scope page's **Tool to tool** section (add the section if it is missing).

### Step W4 — Close
Summarise what's now live (tools and tool-to-tool links), what still needs a key or a plan upgrade, and what was deferred. Suggest the next sensible connector or link for their goals.

> OAuth tools (e.g. Google `gws`) have no key to paste — for those, guide the browser login with the standard scope set (`gws auth login --scopes "$STANDARD"`, from `os/references/google-workspace-cli.md`) instead of a paste step. A Google job the login can't do yet means widening that login, not adding a second one.

---

## Single-tool mode + the new-connector research path

Trigger: "connect {tool}" or a docs URL.

1. **Known tool** (has a reference doc) → jump straight to the guided loop (Step W2) for that one tool.
2. **New tool** (no reference doc) → research first (the sign-up link and cheapest plan come from its docs), run the account check (Step W2, item 0), then connect:
   - **a. Discover** — web-search `"{tool} official API docs"`, `"{tool} CLI"`, `"{tool} MCP server"` to see what exists.
   - **b. Choose the route(s)** — apply the integration rule above: a filtered script (CLI or API) for anything repeated or unattended, a known CLI for known jobs in Claude Code, the MCP for exploring and in plain Chat (directory entry first, custom URL only per the MCP rule above). Connect each route the user will actually use, and test each. State which and why in one line.
   - **c. Research the official docs** (vendor source, not a blog). Extract only what you'll use: auth (how to get the key, header format, scopes, **exact settings path**), connection basics (base URL / install+auth command / server config), 10–20 common operations, gotchas + limits. Record the official doc URL.
   - **d. Write `os/references/{tool}-{mechanism}.md`** — follow the shape of an existing `os/references/*-api.md` or `*-cli.md` (e.g. `stripe-cli.md`) (connection table, object model, common operations with copy-paste examples, gotchas, "append fixes here" footer). **Include a `## 🔑 Get your key` block** (the plain-English 2–4 steps the wizard reads).
   - **e. Register + connect** — add the `.env` placeholder, fill the `os/connections.md` row, then run the guided loop (Step W2) to get the key and verify.

---

## Rules

- **Route by the integration rule** (a filtered script for repeats, a known CLI for known jobs, the MCP for exploring and in plain Chat; connect all three where they exist, and fall back through the register, then the browser, following the routing rule above), unless the user gives an explicit override reason. Record every route, in order, in the `os/connections.md` row (`job | tool | route 1 | route 2 | route 3 | cloud | status | account`), and pick by **Which route, where**.
- **Secrets live only in the local key file (`.env`, gitignored); the user pastes them there and you never read it.** `os/connections.md` and every `os/references/` doc record *that* a tool is connected and *how* — never the credential. Confirm `.env` is gitignored; never echo a pasted key back.
- **Never make a non-technical user edit a file or run a raw command.** They paste a key; you do the rest. Always end a tool on a green ✓ verification, not "it should work now."
- **Official docs only.** Cite the source URL. Don't reconstruct an API from memory — go read current docs.
- **Dedicated, scoped account** where supported; read-only until writes are proven necessary. Never the user's personal login for write access.
- **Lean over complete.** A reference doc the AI scans in 1–2k tokens beats a full API dump.
- **Date-stamp** every connection's *Last checked* so `/audit` flags stale wiring.

## Output

- For new tools: a `os/references/{tool}-{mechanism}.md` (with a `## 🔑 Get your key` block).
- An updated `os/connections.md` row (✓ + date) per tool connected, and an Integrations row per tool-to-tool link.
- A `.env` value written (no secret ever shown in chat).
- A short summary: what's live, what still needs a key, the next suggested connector.

## When NOT to run this

- The user wants advice on *which* tool to pick → `os/references/recommended-stack.md`, not a wiring job.
- The connection already exists and verifies → only re-run to refresh a stale reference doc or add a key.
