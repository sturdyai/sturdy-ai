---
name: setup
description: Fresh-install wizard for a new Sturdy Ai AIOS, and the personal side for a new team member who has cloned their company's AIOS. Use on "run setup", "set me up", "onboard me", "let's get started", "I've joined the team", or right after installing the sturdy-ai-foundation plugin in an empty folder. Interviews the owner, creates one private AIOS repo per area (personal, each company) in their own GitHub accounts, writes CLAUDE.md and deny rules, connects tools and partner admin access, and pairs each repo with a Claude project and cloud environment. Fresh installs only; for wiring tools later use connect.
---

# Setup: build a fresh AIOS (done with the owner, beside them)

Outcome: a working AIOS in this folder, every repo created **in the owner's own GitHub accounts with their own `gh` login**, so Sturdy Ai has no access to any of it. Fresh installs only; there is no migrate mode (converting an old single-repo or repo-per-brain AIOS follows "Converting someone" in Sturdy Ai's structure guide, by hand with the owner).

**The shape you are building (Sturdy Ai standard since 9 Dec 2026)**

```
<this folder>/                    one parent folder, e.g. ~/AIOS (never inside iCloud-synced Documents)
  <slug>-personal-aios/           owner's profile, private: CLAUDE.md, .claude/, os/, raw/, brains/personal/
  <company>-aios/                 the company's org (or profile), private: same layer + brains/<company>/
    os/workspace/<site>/          the website repo, cloned here, ignored by the company repo
```
**One repo per area of life or business = one Claude project = one cloud environment.** Brains are folders inside the repo they belong to (no repo per brain), so a cloud session or scheduled task that attaches one repo sees all of that area. Repos sit side by side, so `../<repo>/` works the same on the Mac and in the cloud. The `sturdy-ai-foundation` plugin carries the logic and updates itself; the repos carry only the owner's content.

## Rules (non-negotiable)

- **Fresh only, or join.** If `BRAINS.md` or a `brains/` folder already exists here or in any repo folder under here, look first: a company repo the owner was **given** (cloned, in an org they are a member of, no personal AIOS of theirs here) means **Join mode** (below). Anything else: stop: "This folder already has an AIOS. Setup is for fresh installs."
- **The repo stands alone.** Every rule a person needs to work in an area goes in that repo (`CLAUDE.md`, `os/`), so a new hire with only the repo and its plugins can work. Account instructions and Claude Desktop settings hold only one person's own preferences, never an area's rule. Each person keeps their own seat, connectors, logins, Claude project and personal AIOS (`templates/aios/os/references/team-rollout.md`).
- **Confirm before creating any repo or system service.** Show the plan table (Step 3), wait for a clear yes. Repos are outward-facing.
- **Owner's accounts only.** Use `gh` as it is logged in. Never ask for a password or token; never touch Sturdy Ai's or anyone else's account. Never invite Sturdy Ai to anything. Never make a repo public except the website, and only if the owner says so.
- **Separate accounts, always** (`os/references/accounts-and-sign-in.md`). One account per business and one for personal life on every platform (Google Workspace, Cloudflare, ElevenLabs, Stripe and the rest), and one per person: co-founders and colleagues each have their own paid Claude account, their own personal AIOS and their own logins, never a shared one. If an existing tool is shared or on the wrong account, say so in one line and offer to move it later; never block setup on it.
- **Never read a dotenv file** (`.env`, `.env.*`). The guard blocks it anyway. Hand the owner `KEY=<value>` lines to paste.
- **Never `git add -A`, pull, rebase, stash or force-push.** Initial commits in a brand-new repo list their paths: `git add -- .`  is acceptable only there, because the repo holds nothing else.
- The owner types their own Mac password and `gh auth login`; you run everything else. If a step needs a terminal prompt, print `NEEDS-TERMINAL <command>` and wait.
- Short, plain English. One question at a time. If the owner is dyslexic or tired of reading, keep replies to a few bullets.

## Join mode: a new team member

For someone joining a company that already has its AIOS. They cloned the company repo and installed its plugins (or their Team or Enterprise organisation pushed them); setup now builds only their personal side. Say it plainly: "You're joining <Company>'s AIOS. I'll set up your personal side and your own project for <Company>. I won't change the company repo."

1. **Check the company repo:** its `CLAUDE.md` has § New here (older repos: carry on, and tell them to ask the owner to add it); `gh api repos/<org>/<repo> --jq .permissions.push` shows they are a member. Read its `CLAUDE.md`, `os/connections.md` and `.claude/settings.json` (`enabledPlugins`).
2. **Step 0** as usual, except the folder holds the company repo (`~/AIOS/<company>-aios`): that is fine. The accounts question is about **them**: their own work Google account on the company domain, their own Claude seat on it, their own Chrome profile, their own GitHub login.
3. **Step 1, personal only:** Q1 to Q7 about them; setup questions A (personal, any employer or work brain; the company area already exists), B for the personal repo only, D and E. Skip C, F and G.
4. **Steps 2 to 5 for the personal repo only.** Its `FLEET_ROWS` and `BRAINS_MANIFEST_ROWS` add one row for the company repo they joined. Never commit to the company repo in Join mode: a gap there (no § New here, a missing tool row) is a suggestion for the owner, in one line.
5. **Step 6, their own logins:** for each tool in the company's `os/connections.md` that their job needs, they sign in with **their own** named login (the owner invites them first; least access). Connectors go on their own account. Keys they create go in their own local key file, named as that register says. Skip Step 6b.
6. **Step 8:** a personal project and environment as usual. For the company: their **own** Claude project named after the company, attached to the company repo; environment: the organisation's shared one if it exists (it shows under **Organization** in the environment picker), else their own made from the company repo's `os/cloud-env/setup.sh`; paste the company repo's `os/context/claude-project-instructions.md`. Weekly AIOS check: only for their personal repo; the company's tasks already run, so never make a second.
7. **Step 9** on the personal repo; then run `verify-setup.sh` read-only in the company repo and report only. Close with: "Open your <Company> project and ask: read CLAUDE.md, index.md and os/handoff.md, then tell me what's in flight."

## Step 0: preflight

Run and read the output; fix what is missing, asking before any install:

```bash
pwd && ls -A
git --version
python3 --version
gh --version && gh auth status
claude plugin list
```
- Folder must be empty (a `.claude/` is fine). Otherwise: ask them to make a new parent folder (suggest `~/AIOS`, outside iCloud-synced Documents because iCloud and git fight over the same files) and restart Claude Code there.
- `gh` missing → offer `brew install gh` on a Mac (needs Homebrew), or on Linux `sudo apt install gh` after adding GitHub's apt repository (`os/references/github-cli.md`; cloud sessions already have it); `gh` not logged in → `NEEDS-TERMINAL gh auth login` (GitHub.com, HTTPS, browser) then `gh auth setup-git`.
- Token must allow creating repos: the default `repo` scope is enough; for an org also `read:org`. If `gh api user/orgs` fails, run `NEEDS-TERMINAL gh auth refresh -s read:org`.
- **The marketplace is public** (`sturdyai/sturdy-ai`, source-available since 1 Dec 2026), so no invite is needed. Check GitHub can be reached with the owner's own login: `gh api repos/sturdyai/sturdy-ai --jq .full_name` must print `sturdyai/sturdy-ai`. Never ask for a token. (Only the Partner plugin's code is private, by read invite.)
- Git must hold the login for background updates (they never prompt, and a `GITHUB_TOKEN` in the environment alone does not authenticate them; the `gh` credential helper does): `gh auth setup-git`, then `gh auth status`. Never write a token to any file. Auto-update itself is switched on later by the scaffold (`autoUpdate: true` on the marketplace in `.claude/settings.json`); the verify script checks both. If `ssh -T git@github.com` does not say "successfully authenticated" (no SSH key), offer (ask first) to append `export CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` to `~/.zshrc`, so installs and updates use HTTPS.
- `claude plugin list` must show `sturdy-ai-foundation@sturdyai-stable` enabled. If not (run the access check above **first**): `claude plugin marketplace add sturdyai/sturdy-ai#stable` (the stable channel, marketplace `sturdyai-stable`: the tested release) then `claude plugin install sturdy-ai-foundation@sturdyai-stable`.
- Get facts: `gh api user --jq '.login'` and `gh api user/orgs --jq '.[].login'`. Confirm the username with the owner.
- **Accounts ready?** Personal use only (no business of their own): ask only "Is your Claude account on your own personal email, with a Personal Chrome profile?" and carry on; no company domain or Workspace is needed. Otherwise ask once: "Does each person have their own work Google account on the company domain, a Claude account signed up with it, and a Chrome profile for each identity (personal, each business, any employer)?" If not, stop here and walk them through § 0 of `${CLAUDE_PLUGIN_ROOT}/skills/setup/templates/aios/os/references/accounts-and-sign-in.md` (checklist page: https://claude.ai/artifact/5mpphhC8UXRvwXuZQNXKZD) one step at a time, then carry on. Claude can't change an account's email, so a Claude account on a personal or shared address means a fresh one on the work email before setup continues.

## Step 1: the interview

Ask **one at a time**; keep the answers for Step 2 (the scaffold writes `os/aios-intake.md` from `INTAKE_ANSWERS`). Seven core questions, hard cap, then the setup questions.

1. **Who are you, what do you do or sell, and to whom?** Name (full and first), role, offer, customers.
2. **Optional: paste one thing you wrote recently, raw.** A seed only: their full voice is learned from their sent mail, meetings and posts once tools are connected (Step 8e), so nobody types examples. If they paste, it must be raw, not typed fresh ("If we write it now, our chat has already shaped it"). Skip if they'd rather not.
3. **Your 2 or 3 biggest priorities for the next 90 days.** Push back on "grow my business": ask for a number, a deadline or a deliverable.
4. **Where does revenue land, and where is it tracked?**
5. **Where do you talk to customers, your team and the world?** Email, chat, social.
6. **Where do meeting notes and important documents live?**
7. **What one task eats your week, and where do you track work?**

Then the **setup questions** (these are logistics, not intake):

- **A. Areas and brains.** Which areas of life and business do they have? These are also their identities. Ask outright: "Do you work for an employer, and do you run any other businesses? What are they called?" Each identity (personal, each business, each employer) gets its own Google account and its own Chrome profile, named after the identity, with their name and photo underneath and its own theme colour (brand colour for a business or employer, their pick for personal), as in `os/references/accounts-and-sign-in.md` § 0. Check one exists per identity and note any missing in `os/connections.md`. Offer the usual: **personal** (private life: career, health, money, legal, housing, contacts), one **company** area per *active* business they run, and a **work** brain per employer or client they work for (a work brain lives in the personal repo unless it is a business of theirs). Dormant side ventures stay brains inside the personal repo until they go active. For each brain: a short name (kebab-case), a type, one line of scope, one line of what is out of scope. The personal brain is always named `personal`.
- **B. Repos.** One private AIOS repo per area: `<slug>-personal-aios` on their profile (holds `personal` and any work or dormant brains), and `<company>-aios` per active business in that company's org (`gh api user/orgs`; ask which org if several; their profile if no org). Each company repo holds that company's brain(s). Also a three-letter **key prefix** per repo (`VIP_`-style for personal, e.g. `ABC_` for a company), used for every key that repo's environment holds.
- **C. Website.** Do they have a website repo (clone it) or want an empty one created (name, org, public or private; default private, make public only if they say so)? Skip if none.
- **D. Reply style.** Short bullet answers, or fuller? (Default: short, bullets, plain English.)
- **E. Repo names.** Confirm `<slug>-personal-aios` and each `<company>-aios` (company short name, kebab-case).

- **F. Partner admin access.** "Do you want Sturdy Ai to help you run your business tools? If yes, you invite `team@sturdyai.uk` as an admin on each one (Step 6b); your passwords never change hands." Default yes with `team@sturdyai.uk`; they may give another email or say no (then skip Step 6b and set `PARTNER_EMAIL` to `none`).

- **G. Who else works in each company?** Each co-founder or colleague gets **their own setup on their own Claude account** (their own paid plan, personal AIOS and projects), never a shared login. The first person to run setup creates the company org and `<company>-aios`; each colleague is added to the org as a member with their own GitHub login (`gh api -X PUT orgs/<org>/memberships/<login> -f role=member`, run by an org owner, with their yes). When a colleague later runs setup, the company repo already exists: they follow its `CLAUDE.md` § New here and setup runs in **Join mode** for them. On a Team or Enterprise plan, offer the Owner setup in `os/references/team-rollout.md` (managed settings push the plugins to everyone; one shared cloud environment) once the company repo exists (Step 8).

- **H. Design system per area.** Every repo is paired with exactly one design system, which every artifact made there follows. Ask per area: "Do you already have a brand: a design system, a brand guide or logo files, or a website whose look we should copy?" Note the source for Step 8b: an existing Design System artifact, a brand folder, a website URL, or none (then Step 8b builds a plain starter they approve). Personal areas usually take a general, neutral system. A dormant venture kept as a brain in the personal repo, with its own site, gets its own system, named in that brain's `CLAUDE.md`.

Compute `slug` = their first name, lower-case kebab.

## Step 2: write the answers files

Write **one `answers-<repo>.json` per repo** (outside every repo: use the session scratchpad or `mktemp -d`; they hold voice samples and must never be committed). Shared keys are the same in each file; the per-repo keys differ. Keys:

| Key | Value |
|---|---|
| `FULL_NAME`, `FIRST_NAME`, `GH_USER` | from Q1 and the checks |
| `AIOS_REPO`, `REPO_SLUG` | per repo: the repo name, and `<owner>/<repo>` |
| `AIOS_TITLE` | per repo, e.g. `Jane Smith's personal AIOS` or `Smith Studio's AIOS` |
| `AREA_NAME` | per repo, the area's plain name, used for its Claude project, cloud environment and task names: `Personal`, or the company's name (e.g. `Smith Studio`) |
| `REPO_SCOPE` | per repo, one line, e.g. `Jane's private life` or `Smith Studio: clients, delivery and money` |
| `KEY_PREFIX` | per repo, three letters, no underscore (from B) |
| `FLEET_ROWS` | personal repo: one row per AIOS repo, `\| \`<owner>/<repo>\` \| <brains it holds> \| <project> · <environment> \|`. Company repo: only the company's own repos, never the personal repo (a new hire reads it and can't open it) |
| `ABOUT_ME` | per repo, 2 to 4 sentences. Personal repo: who they are (Q1, Q7). Company repo: what the business does and sells, to whom, who owns it and who works there, written so a new hire understands it |
| `PRIORITIES` | numbered list from Q3 |
| `REPLY_STYLE` | one or two bullets from D. In a company repo this is the house default for everyone; the owner's own needs (an accessibility format, say) go in their account instructions (Step 4.4) too. E.g. `- Short replies by default: bullets, plain English. Full detail only when asked or for a finished document.` |
| `BRAINS_TABLE` | per repo, only the brains in that repo: `\| Name \| \`brains/<name>/\` \| <owner>/<repo> \| scope \|` |
| `BRAINS_MANIFEST_ROWS` | personal repo: **every** brain in every repo. Company repo: only the company's brains (its own and any sibling company repo), never the personal brain. Folder relative to that repo: `\| Name \| \`brains/<name>/\` or \`../<repo>/brains/<name>/\` \| <owner>/<repo> \| private \| scope \|` |
| `INDEX_BRAIN_LINKS` | per repo: `- [[brains/<name>/index\|<name>]]: scope` per brain in that repo |
| `OWN_SKILLS_SECTION` | empty string (a place for the owner's own skills later) |
| `INTAKE_ANSWERS` | Q1, Q3 to Q7 and A to E as `## Qn` sections. **Skip Q2**: voice samples go only in `os/references/voice.md` |
| `DATE` (brain files) | today, `YYYY-MM-DD` |
| `CLOUD_NPM_PACKAGES_LINE` | `npm install -g <packages> > /tmp/setup-npm.log 2>&1 \|\| echo "setup: npm globals failed, session continues"` for the CLIs chosen in Step 6 (npm names, e.g. `@stripe/cli twilio-cli`), or a comment `# none yet`. Not `brew`: this runs on Ubuntu. A non-npm install (HeyGen's curl line, pip, apt) goes in the script's pip/apt sections by hand after the scaffold |
| `CLOUD_NODE_CLIS` | the command names of those Node CLIs that call the internet, space-separated (e.g. `calcom clay apify`), or empty. Each gets a `NODE_USE_ENV_PROXY=1` wrapper, because Node ignores the cloud proxy otherwise |
| `AIOS_PATH` | per repo: absolute path of that repo's folder |
| `PLIST_LABEL` | per repo: `uk.sturdyai.aios-raw-watch.<repo>` |
| `DESIGN_SYSTEM` | per repo, the paired design system's name from H, `Design System · <AREA_NAME>` unless they already have one with another name. Step 8b adds its artifact link to the line once it exists |
| `PARTNER_EMAIL` | the partner's email for admin invites (question F). Default `team@sturdyai.uk` (Sturdy Ai). |

Validate each before writing anything real: `python3 "${CLAUDE_PLUGIN_ROOT}/skills/setup/scripts/scaffold.py" aios answers-<repo>.json <repo> --check` must report no UNRESOLVED placeholders.

## Step 3: show the plan, get the yes

Print one table and ask "OK to create these?":

| What | Where | Visibility |
|---|---|---|
| Personal AIOS repo (holds `brains/personal/`) | `<user>/<slug>-personal-aios` | **private** |
| Company AIOS repo(s) (holds `brains/<company>/`) | `<org>/<company>-aios` | private |
| Website (if any) | `<org>/<site>` | private or public as chosen |
| One Claude project + one cloud environment per repo | your claude.ai account (you click Create) | private to you |
| Plugins for each repo (Step 4.1b), listed by name | installed in that repo, and on claude.ai by you | your account |
| Partner admin invites (if yes) | your business tools, invited by you in each one | in your tools |
| In-tray watcher (Mac only) | a macOS LaunchAgent, notification only; none in the cloud | local |

Say: "These are all in your accounts. Sturdy Ai gets no access. Colleagues each run their own setup on their own Claude account: they clone the company repo, install its plugins and say run setup." Stop until they say yes.

## Step 4: build each repo (personal first, then each company)

For each repo, from the parent folder, with `R=<repo-folder>`:

1. `python3 "${CLAUDE_PLUGIN_ROOT}/skills/setup/scripts/scaffold.py" aios answers-<repo>.json "$R"` : writes CLAUDE.md, BRAINS.md, index.md, `.claude/settings.json` (deny rules, plugin marketplace with auto-update), `.gitignore`, `os/…`, `raw/README.md`, `brains/README.md`, `.obsidian/`.
1b. **Plugins for this repo, each by name.** Never rely on one plugin pulling in another through its dependencies: that is only a safety net. From the identities in question A, recommend the full list for this repo and show it before installing:

    | Repo | Install each of these |
    |---|---|
    | `<slug>-personal-aios` | `sturdy-ai-foundation`, `sturdy-ai-personal`, plus `sturdy-ai-work` if they work for an employer |
    | `<company>-aios` | `sturdy-ai-foundation`, `sturdy-ai-business`, plus the sector plugin if one fits (today on stable: `sturdy-ai-voice-agency`, `sturdy-ai-artist`; check `claude plugin marketplace list`) |

    Then, from inside `$R`, for each one that `claude plugin list` doesn't already show enabled for this project: `claude plugin install <plugin>@sturdyai-stable --scope project` (this writes it into `enabledPlugins` in `$R/.claude/settings.json`). Partner is never installed here: it is by licence only. Afterwards check `$R/.claude/settings.json` still has `"autoUpdate": true` on the `sturdyai-stable` entry: `claude plugin install --scope project` can rewrite the file without it, so put it back if missing. Keep the list: Step 8 has them press **Install** on the same plugins on claude.ai. These project-scope installs serve Claude Code in a terminal; the desktop app's Code tab needs no install of its own, because it loads the claude.ai account copies from Step 8 in every repo (and prefers them over these).
2. **Each brain in this repo:** write `brain-answers.json` (BRAIN_NAME, BRAIN_TYPE, BRAIN_SCOPE, BRAIN_OUT_OF_SCOPE, BRAIN_VISIBILITY=private, DATE), then `python3 "${CLAUDE_PLUGIN_ROOT}/skills/setup/scripts/scaffold.py" brain brain-answers.json "$R/brains/<name>"`. The brain is a folder tracked by this repo, not a repo of its own.
3. `mkdir -p "$R/os/context" "$R/os/workspace"`, then write by hand from the answers (idempotent, short):
   - Both repos: `os/context/about-me.md` (Q1, Q7) and `os/references/voice.md` from `${CLAUDE_PLUGIN_ROOT}/skills/voice/references/profile-template.md` (owner, identity and today's date filled in; any Q2 sample under `Examples`, verbatim). Step 8e fills in the rest. Company repo also: `os/context/about-business.md` (Q1, Q4) and `os/context/priorities.md` (Q3, the business ones). Personal repo: `os/context/priorities.md` (Q3, the personal ones).
   - `os/connections.md` (already has the routing rule at the top): **one account, one register.** Each repo's file lists only the tools on *that* area's accounts: business tools in the company repo, personal ones in the personal repo. A repo that borrows another's account writes "uses `<repo>`'s account" instead of a second row. Fill the 7 job rows with the tool name in Route 1 for now (Q4 → Revenue/financials; Q5 → Customer interactions, Calendar, Communication; Q6 → Meeting intelligence, Knowledge/files; Q7 → Project/task tracking). Say "not decided" where they have no tool. Step 6 fills every route and the status.
   - `os/aios-intake.md` is written by the scaffold from `INTAKE_ANSWERS`; check it reads well.
4. Personal repo only: draft **`os/context/claude-account-instructions.md`**: a block of at most about 1,500 characters for claude.ai → Settings → Profile ("What personal preferences should Claude consider?"). It carries: who they are in two sentences, reply style, voice rules, "never send, post, pay or delete without my yes", "my knowledge lives in my AIOS repos; read the repo's CLAUDE.md and index.md first". The file holds paste-ready text only, no heading line. Tell the owner **they** paste it (account settings are theirs to change); do not try to automate it. It is **personal only**: nothing a colleague would also need goes here, because a new hire never sees it. A rule for an area goes in that repo's `CLAUDE.md`.
4b. Every repo: draft **`os/context/claude-project-instructions.md`**, the paste-ready instructions for this repo's Claude project (Step 8.3), at most about 3,000 characters, no heading line. It carries: what the project is for (working IN this area) and what belongs in another area's project; the repo and its brains, and the routing rule (each fact in one brain); reply style and voice; "never send, post, pay or delete without my yes"; shipping ("verified means pushed to main; land only the files you touched"); and how to work here (one thread per task, titled by its goal). Everyone who works in this area pastes the same file into their own project, so nothing personal to one person goes in it. End it with this section, word for word, with their first name in place of `<owner>`:

   ```
   ## Closing threads
   - Resolve a thread the moment its goal is achieved and verified (merged, promoted, or <owner> confirmed) and say so in one line. Any new message from <owner> reopens it, so closing is safe.
   - Never resolve while the goal isn't met or while it waits on <owner> (decision, review, merge, reminder).
   - On every wake, sweep for done threads still open and resolve them.
   ```

   Also write a one-line **goal** for the project's General tab at the top of the same file, marked `Goal:`.

   **More than one repo:** also add the `## Cross-project hand-offs` block from `templates/aios/os/references/cross-project-handoffs.md` § The rules, with one owner line per area, so each project hands work to the one that owns it and the owner never relays.
5. `git -C "$R" init -b main`, then **show the owner** `git config user.name` / `user.email` and ask "commit as this?" (once; reuse the answer for every repo). If unset or wrong, ask for the right name and email and set them **for each repo only** (a Mac often carries someone else's global identity). Then `git -C "$R" add -- .` and `git -C "$R" commit -m "AIOS: fresh setup"`.

## Step 5: create the repos on GitHub

In order, personal first; stop and report on the first failure:

```bash
gh repo create <user>/<slug>-personal-aios --private --source=<slug>-personal-aios --remote=origin --push
gh repo create <org>/<company>-aios --private --source=<company>-aios --remote=origin --push
```
If a repo already exists, ask before reusing it. **A colleague's company repo** (question G, a co-founder already set it up): don't scaffold or create it; `gh repo clone <org>/<company>-aios` beside the personal repo, check `git -C <company>-aios log -1` works with their own login, and build only their personal repo fresh. Then **verify every repo is private**: `gh repo view <owner>/<repo> --json visibility -q .visibility` must print `PRIVATE`. If not, stop and fix it.

**Website:** `gh repo create <org>/<site> --private|--public` then `gh repo clone <org>/<site> <company>-aios/os/workspace/<site>`, or just `gh repo clone` if it exists. Add one line to the "Where things live" note in that repo's CLAUDE.md, e.g. `- Website → \`os/workspace/<site>/\` (<org>/<site>, own repo, ignored here)`. Do not build the site. A "warning: cloned an empty repository" from `gh repo clone` is expected. The `.gitignore` already excludes `os/workspace/*/`: confirm with `git -C <company>-aios check-ignore -v os/workspace/<site>/README.md`.

## Step 6: connect tools (every route)

For each tool they named in Q4 to Q7, find **every route that exists** (MCP, CLI, API) and connect all of them, so a second route is ready when the first fails. Order them by the integration rule: **known jobs by script or CLI, exploring by MCP, plain Chat MCP only** (`CLAUDE.md` has the rule; `/sturdy-ai-foundation:connect` walks one tool end to end and does the research):

- **MCP** (Gmail, Calendar, Drive, Slack, Notion and most chat tools) over OAuth: look in Claude's connector directory first (claude.ai → Settings → Connectors → Browse, or the in-app Plugins/Connectors list) and use the official entry. Add a custom connector by URL (or `claude mcp add`) only when the directory has none or its version lacks a tool the job needs; say which tool is missing and get the owner's OK first. **Add it once, on the account:** the Connectors page in the desktop app (no restart) or on claude.ai (same list; the desktop app shows it after a quit and reopen, so don't press its stale Add meanwhile). It is connected when a read-only call works from a Code tab session. Guide them; they log in themselves.
- **Least access, from the start, on every route:** grant only what the solutions being delivered need. MCP: set each tool in claude.ai and in Claude Desktop to *Always allow* (reads in use), *Needs approval* (writes, sends, posts, deletes in use) or *Off* (unused), and mirror it in `.claude/settings.json`. API keys: the narrowest scopes the vendor offers. CLIs: log in with only the scopes needed. Record it in the Permissions table in `os/connections.md`; widen later only when a new solution needs it, saying why. (`/sturdy-ai-foundation:connect` has the detail.)
- **CLI** (`gh`, `git`, `wrangler`, `stripe`, `gws` and so on): install it and log in through the CLI's own login. `gh` is already done.
- **API** (needed for anything unattended): a script saved in the repo. **Name every key after the platform that uses it** (`Claude Desktop` for every key: the local key file, CLIs and connectors alike; only a cloud scheduled task's secret is named after that scheduled task), never after the owner, the company or the AIOS; tell them the exact name to type. A wrongly named key: rename it in the vendor dashboard, or make a new one, swap it in and expire the old. Record it in the Key names table in `os/connections.md`. The owner pastes the `KEY=<value>` line **only into their own gitignored local key file**; you never read it and never echo a key.

Before the first tool, read them `os/references/accounts-and-sign-in.md` § 2 once, in five short bullets (Sign in with Google; with Apple, Share My Email, never Hide My Email; passkeys on and SMS codes off; password and code in Apple Passwords only as a last resort; a passkey on the Google account itself).

For each tool: first ask "Do you already have a <tool> account, and is it this business's own (not personal, not shared with someone else)?". If not, give the sign-up link from `os/references/recommended-stack.md` (the standard stack: Core, then Business for a company repo or Personal and Work for a personal one, then build and vertical add-ons; a slot with no tool yet gets our pick from there) and the cheapest plan that does the job (any paid plan needs their explicit yes), tell them to sign up with **Sign in with Google** using that area's own Google account (the company's for business tools) and a passkey where offered, and come back, and wait for them to say done. Never sign up for them and never type a password or card. Then connect route 1, verify with a read-only call, then route 2 and 3 the same way where they exist (say "no CLI exists" rather than inventing one). Write the row in `os/connections.md` as `Job | route 1 | route 2 | route 3 | status | account` (account: `yes`, `created <date>` or `skipped`; a skipped tool stays `not connected`) (`mcp:<server> (directory)` or `mcp:<server> (custom: <reason>)`, `cli:<command>`, `api:<script>`; status `✓ <date>` only when every listed route verified, else `partial: <which route fails>`). Work through the tools one at a time, most important first; if the owner is tired, finish the one they care most about and leave the rest as `not connected` with the routes noted, to continue later with `/sturdy-ai-foundation:connect`. Add any CLI they will need in a cloud scheduled task to `CLOUD_NPM_PACKAGES_LINE`.

## Step 6b: partner admin access

Skip if the owner said no in question F. Otherwise, with their yes, they invite the partner (`PARTNER_EMAIL`, default `team@sturdyai.uk`) as an **admin** on each **business** tool, so the partner can help without ever holding passwords:

| Tool | Where the owner clicks |
|---|---|
| Cloud project (Google Cloud, Azure, AWS) | Project → IAM → Grant access → partner email → an admin or owner role the owner chooses |
| Cloudflare | Manage Account → Members → Invite → Administrator |
| CRM (HubSpot, Attio, Pipedrive …) | Settings → Users → Invite → admin |
| Meta Business | Business settings → People → Add → partner email, admin access to the business assets |
| Website host (Vercel, Netlify, WordPress, Squarespace …) | Team or Users settings → Invite → admin |

Only tools the owner actually uses and that belong to the business. The owner does the click (it is their account); you give the exact path, wait for "done", and never ask for a password or code. Then add one row each to **Partner access** in the company repo's `os/connections.md`: tool, role, date invited, accepted yes/no.

**Never invite the partner to:** any of their AIOS repos (personal or company), their GitHub org, their inbox, meeting notes, their Claude account or the bank. Their data stays theirs: updates arrive through the plugin, drift is fixed by the weekly AIOS check (Step 8), and support runs on shared session links and screenshots. If a tool holds one of those, skip it and say why in one line.

## Step 7: raw/ auto-sync (in-tray watcher)

`raw/` is the local in-tray: the owner drops files, the AIOS files them into brains with `/sturdy-ai-foundation:ingest`. The watcher makes sure nothing sits there unnoticed: it **only counts files and shows a notification**; it never moves, reads or uploads anything. Ask a yes, then:

Do this once per repo (each has its own `raw/`), from inside that repo's folder. `os/launchd/aios-raw-watch.plist` was rendered by the scaffold from the `.plist.tmpl`; its Label must equal that repo's `PLIST_LABEL`.

```bash
cp os/launchd/aios-raw-watch.plist ~/Library/LaunchAgents/<PLIST_LABEL>.plist
launchctl bootout gui/$(id -u)/<PLIST_LABEL> 2>/dev/null || true   # idempotent re-run
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/<PLIST_LABEL>.plist
launchctl print gui/$(id -u)/<PLIST_LABEL> | head -5
bash os/launchd/raw-watch.sh "$PWD/raw"    # silent when raw/ is empty
```
The catch-up of each repo from GitHub happens separately, at each session start, through the plugin's SessionStart hook. Mention to the owner that auto-filing (running `/ingest` unattended) is a separate, opt-in step they can ask for later.

**Cloud path (not on a Mac, or a cloud-only owner):** skip the LaunchAgent. `raw/` is gitignored, so the cloud never sees it: in a cloud thread, files arrive as uploads and are ingested there and then. Any other job that would be a LaunchAgent or cron job on the Mac becomes a **cloud scheduled task** in that repo's environment (Step 8.5; bolt it onto the Weekly AIOS check when the cadence matches), and anything it installs goes in `os/cloud-env/setup.sh`. Rule: `os/references/cloud-readiness.md`.

## Step 8: Claude projects and cloud environments (one each per repo)

The owner does the clicks (their account; creating a project may ask them to verify their device); you give the exact path and wait for "done". Follow `os/references/cloud-environment.md` in each repo.

**Say this plainly first:** "I can't install to your Claude account, so I'll name each plugin and connector and you press **Install** or **Connect** on the Plugins page in the desktop app, then sign in where asked. It's usually 3 or 4 Install clicks plus the sign-ins; I do everything else." Then give one list, by name: the Sturdy Ai plugins from Step 4.1b, each tool's plugin from Step 6 (`recommended-stack.md` table, claude.ai column) and each connector that still needs adding. Never install any of them locally for the owner (`claude plugin install` at user scope, or **Install locally**): a local install stays on that Mac and never reaches claude.ai or cloud sessions. The Step 4.1b project-scope entries are the one exception, for Claude Code in a terminal.


1. **Plugin in the cloud:** claude.ai/customize/plugins → Add marketplace → the plain `sturdyai/sturdy-ai` (the box rejects `#stable`; `stable` is the default branch, so this gives `sturdyai-stable`) then press **Install** on every plugin from Step 4.1b's lists, one by one, by name (Foundation, Business, Personal, Work, the sector plugin: whichever their repos use). In the Add marketplace dialog, leave **Sync automatically** on, so cloud sessions get each release too. A cloud session does not add a marketplace that is only listed in the repo's settings, so without this the shared skills are missing in the cloud. The claude.ai install covers the Claude app's chat (Cowork merged into it in September 2026), cloud sessions and the desktop app's Code tab: the desktop app hands every account plugin to each new Code tab session and uses it in place of a Mac copy (checked on a Mac 11 Dec 2026). The Step 4.1b project-scope install is for Claude Code in a terminal. A Mac install never goes up to claude.ai.
2. **One cloud environment per repo**, named `AREA_NAME` (`Personal`, the company name). On a Team or Enterprise plan the company's can be an organisation-shared environment an Owner makes instead (`os/references/team-rollout.md`), so colleagues don't each rebuild it: paste that repo's `os/cloud-env/setup.sh` as the Setup script (it installs the Step 6 CLIs by npm, pip or apt and wraps the Node ones for the proxy). Keys: each one as a **network secret** bound to its vendor's API host, only under that repo's prefix; the CLI holds a placeholder (`STRIPE_API_KEY=sk_live_proxy_injected`) and the proxy swaps in the real key, so no session sees it. Plain variables only for non-secret ids. Never a key in the script. Then start one session in the environment and run each CLI's read-only check (`os/connections.md` Cloud column) before calling it ✓.
3. **One Claude project per repo: this is where they work from now on.** Walk it one repo at a time, waiting for "done" after each line:
   - claude.ai → Code → **New project**, named after the area (`Personal`, the company name). Pin it.
   - **Environment tab:** attach this repo, select this repo's environment, and under **Your computer** add this repo's folder on the Mac (`<this folder>/<repo>`). The personal project may also attach the company repos for cross-area work (a morning brief).
   - **General:** paste the `Goal:` line from `os/context/claude-project-instructions.md` into "What do you want to work on?". **Memory → Project instructions:** paste the rest of that file.
   - **Models:** the same pair in every project: the coordinator on the current Opus, and threads on the current Opus at Medium effort. Client, money and release work asks for High in the task itself. Scheduled tasks run on the current Sonnet at Medium. Full rule set: `/sturdy-ai-foundation:model-picker`.
   - **Notifications:** needs-input and the project chat on, thread replies off.
   - Then tell them how it works, in three bullets: ask in the project chat and Claude starts a thread for each task, titled by its goal; check the thread for results and decisions; finished threads get resolved. Plain chats outside a project are for one-off questions only (Step 8c).
3b. **More than one project: connect them.** Once every project exists, follow `os/references/cross-project-handoffs.md` § Set up: copy each project's chat link into the hub's `cross-project.md` (the hub is the personal project unless they name another), and the hub sends the address book to each project with native project messaging (Pro, Max and Ultra plans; on Team or Enterprise, the Chrome relay fallback on that page). Test one question each way; the owner answers the first Allow card.
4. Fill the project and environment names into the `FLEET_ROWS` table if they differ from the plan, in every repo, and push.
5. **Weekly AIOS check, one cloud scheduled task per repo.** First look in the desktop app's **Scheduled** list: if a task named `Weekly AIOS check · <area>` (or the older `· <repo>`) already exists, leave it and skip this step (never make a second). Otherwise create it (Scheduled → New task → **Cloud**, or `/schedule`), named `Weekly AIOS check · <area>` (the company's plain name, or `Personal`; naming rule in `os/references/cadence-and-routines.md`), and check its row in the `## Scheduled tasks` register in that repo's `CLAUDE.md` (the scaffold wrote it): every Monday 07:00 their time, that repo attached, that repo's environment, the prompt from the repo's `os/ROUTINES.md` § "Weekly AIOS check". Ask them to press **Run now** once and check it writes a line to `os/maintenance-log.md`. This is how the AIOS stays on the current Sturdy Ai standard without Sturdy Ai ever having access. A scheduled task is a cloud routine on the account that made it: a colleague never sees it and it doesn't travel with the repo, which is why every task has a row in the register.
5b. **Team or Enterprise plan with colleagues (company repo only, optional).** Ask once: "Will others work in <Company> on your Claude organisation?" On a yes and if they are an Owner, walk `os/references/team-rollout.md` § Owner setup one step at a time (managed settings for the plugins, one shared environment, then the default environment). Their clicks. On Pro or Max, skip: each colleague follows § New here in the company repo's `CLAUDE.md`.
6. **Offer the Daily Brief (optional, never pushed).** Ask once: "Want a Daily Brief each weekday morning, made from your own email, calendar and news, with an optional spoken version?" On a yes, walk them through `os/ROUTINES.md` § 1 one step at a time, waiting for "done" after each (connectors on claude.ai are their clicks). On a no or "later", say they can ask "set up my daily brief" any time, and move on.

Read them the one limit that matters: in cloud project threads repo hooks may not run, so cloud connectors stay read or draft scoped, and a "send an email" request must be refused before go-live (test it once).

## Step 8b: pair each repo with its design system

Every repo names exactly one design system in its `CLAUDE.md` (`**Design system: <name> (<link>), applies to every artifact.**`), so every artifact follows it in every session, cloud and scheduled tasks included, without the owner asking. Do this for each repo; never skip it.

1. **Find the source** (from question H), first match wins:
   - an existing Design System artifact on their account (`list_artifacts` with type `Design System`): use it as it is;
   - a brand folder in a brain (`design-system/`, a brand guide, logo files): build from it;
   - the area's website: build from the live site, with colours, fonts and logo lifted exactly from its CSS and images (Apify if the page won't load);
   - nothing: a plain starter built from the Design System type's defaults, with one accent colour and one typeface the owner picks. Never invent a brand from taste beyond that.
2. **Build it** as an artifact from the **Design System** type (`create_from_type`), titled `Design System · <AREA_NAME>`, following the type's own instructions (README as the brand book, `tokens.json`, a few component previews, the logo as an asset). Keep the source in `brains/<brain>/outputs/design-system/` so it can be rebuilt. Artifacts start private; say so.
3. **Record it** in three places (for a brain-level system, the brain's own `CLAUDE.md` takes the line instead of the repo's): the `Design system:` line in that repo's `CLAUDE.md` (name plus link), a `design-system` page in the brain's `wiki/`, and the brain's `index.md`.
4. **Check** by making one small artifact in that repo's project (a one-slide title card will do) and confirm it picked the system up without being told.

## Step 8c: chats outside projects (Claude desktop app, optional)

Project threads are the default place for work (Step 8). Only if the owner also works in plain desktop chats: offer the HQ and Missions pattern (`/sturdy-ai-foundation:hq-and-missions`) with one sidebar section per repo's area, and add one line `Sidebar sections: <names>` to the personal repo's `CLAUDE.md` under "Claude projects and chats" (personal repo only: desktop habits never go in a company repo). Skip in terminal Claude Code.

## Step 8d: vertical add-on

If a company's business matches an add-on in the `sturdyai-stable` marketplace (`claude plugin marketplace list` / the marketplace README; today: `sturdy-ai-artist` for artists), offer it: add it to the owner's Step 8 Install list (they press **Install** on the Plugins page), and for the terminal run `claude plugin install <add-on>@sturdyai-stable --scope project` from inside that company's repo, then run its own setup skill (for the artist add-on: `/sturdy-ai-artist:artist-setup`). Then connect any tools in its README's **Needs** section the Step 6 way (`os/references/recommended-stack.md` § 5). Nothing client-specific goes into a plugin.

## Step 8e: learn their voice

A standard step, once tools are wired. For each repo, run `/sturdy-ai-foundation:voice` in Learn mode: it finds every connected source for that identity (mail, meetings, Slack, Drive, website, posts, CRM, brand guide), asks "am I missing anywhere your voice lives?", reads them read-only (MCP, CLI or API, then Chrome, then computer use), asks 5 to 8 questions and calibrates on three drafts. They never type examples. Ask before texts or WhatsApp. Only if the session runs out of time, make it the first job of their next session.

## Step 9: verify, push, close

1. In each repo, commit and push anything changed since Step 4 with the `push` skill (list the paths). The verify script needs a clean tree and nothing unpushed. If `${CLAUDE_PLUGIN_ROOT}` is empty in the shell, run `bash "$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-foundation/*/ | sort -V | tail -1)scripts/push-paths.sh"` instead. A trailing `FAST-FORWARDED …` line from it is normal (it caught up with origin).
2. Run `bash "${CLAUDE_PLUGIN_ROOT}/skills/setup/scripts/verify-setup.sh"` from **each** repo's root. Every line must PASS. Fix and re-run; never report done on a FAIL.
3. Print **three lines**, no menu:
   ```
   ✓ Setup done. Your AIOS knows who you are, what you do, what matters this quarter and how you sound.
   Now: paste <slug>-personal-aios/os/context/claude-account-instructions.md into claude.ai → Settings → Profile. Then open your <main project> project and ask there: "what should I focus on this week?"
   Next: connect your first tool (/sturdy-ai-foundation:connect), drop a file in raw/ and say "process my raw".
   ```
4. When they ask "what should I focus on this week?", answer using only the new context files: three bullets in their voice, each tied to a stated priority, ending with the single best Monday action and "where could AI be leveraged here?".

## Idempotency and failure

- A failed step leaves everything before it in place. Report the exact error and the command to resume; do not delete repos to "start clean" without asking.
- Re-running on a folder that already has `BRAINS.md` refuses (Rule 1). A half-built setup (one repo pushed, the next not) is resumed at that repo's Step 4 or 5 after the owner says so.
