# Connections

> **Routing rule (read first).** Check where you are running (Mac or cloud): the **Cloud** column says which routes work in a cloud thread or scheduled task. Use the first route that works there. If it fails, say which route failed and use the next. Reads may switch after telling the user. Anything that sends, posts, spends, deletes or changes asks "OK?" before a second route. Email is drafts only. Never read a key file.

Registry of every system your AIOS can reach. Filled by `/sturdy-ai-foundation:setup` from your answers; expanded as you wire new tools with `/sturdy-ai-foundation:connect`. `/sturdy-ai-foundation:audit` checks this file for domain coverage and freshness.

Every route a tool offers gets connected, so the next one is ready when the first fails. Routes are **MCP** (chat and one-offs), **CLI** (control and repeat jobs), **API** (anything that runs with nobody there; a script saved in the repo). API keys are pasted **by you, only into your gitignored local key file** (`.env`). This file records *that* a route works, never the key.

| Job | Tool | Route 1 | Route 2 | Route 3 | Cloud | Status | Account |
|---|---|---|---|---|---|---|---|
| Revenue / financials | _not yet chosen_ | | | | | not connected | |
| Customer interactions | _not yet chosen_ | | | | | not connected | |
| Calendar | _not yet chosen_ | | | | | not connected | |
| Communication | _not yet chosen_ | | | | | not connected | |
| Project / task tracking | _not yet chosen_ | | | | | not connected | |
| Meeting intelligence | _not yet chosen_ | | | | | not connected | |
| Knowledge / files | _not yet chosen_ | | | | | not connected | |

**Account** is `yes`, `created <date>` or `skipped` (asked before connecting; never created for you). **Status** is `not connected`, `✓ <date>` (every listed route verified with a read-only call) or `partial: <which route fails>`. An MCP route works only once the connector is added on claude.ai **and** in Claude Desktop (Plugins → Connectors): the browser one does not carry over to the app. Write each route as `mcp:<server> (directory)` or `mcp:<server> (custom: <reason>)`, `cli:<command>` or `api:<script>`, and write `none` if the tool has no such route. **Cloud** lists the routes that work in this repo's cloud environment (`mcp`, `cli`, `api` or `none`). A tool another repo's account owns is one row: `uses <repo>'s account`.

**This registry is tool-agnostic: it mirrors *your* stack, whatever it is.** If you already run Asana, Xero, HubSpot and so on, wire those. Greenfield and want a steer? See `references/recommended-stack.md` for tools Sturdy Ai knows best: a starting point, never a requirement.

When you wire a new tool, also save `references/{tool}-api.md` (or `-cli.md`) with the endpoints, auth flow and common queries: researched once, saved forever.

## Key names

Every API key, token or auth connection is named after the **platform that uses it**, never after you, your company, the AIOS or a vendor default: `Claude Desktop` for every key, whether it goes in your local key file, a CLI or a connector; only a cloud scheduled task's network secret is named after that scheduled task. If a key has the wrong name, rename it in the vendor's dashboard, or make a new one with the right name, swap it in and expire the old one. This table records names only, never values.

| Tool | Key name | Used by | Created | Status |
|---|---|---|---|---|
| _none yet_ | | | | |

## Permissions

Every route gets **only the access the solutions in use need**, set when it is connected, never "everything to save time". MCP tools are set in claude.ai **and** in Claude Desktop (and mirrored in `.claude/settings.json`): reads in use *Always allow*, writes/sends/posts/deletes in use *Needs approval*, everything else *Off*. API keys get the narrowest scopes; CLIs log in with only the scopes needed. Widen only when a new job needs it, and note why.

| Tool | Route | Allowed | Needs approval | Off / not granted | Why (which job) | Set on |
|---|---|---|---|---|---|---|
| _none yet_ | | | | | | |

## Partner access

Admin invites given to your support partner so they can help you without ever holding your passwords. Recorded by `/sturdy-ai-foundation:setup` (step "partner admin access"). Your company AIOS repo only if you said yes during setup. **Never** on your personal repo, your inbox, meeting notes, your Claude account or your bank.

Partner email: `{{PARTNER_EMAIL}}`

| Tool | Invited as | Invited on | Accepted | Notes |
|---|---|---|---|---|
| _none yet_ | | | | |

To end the arrangement, remove the partner from each row above, then mark it removed here.

## Platform / updates: the sturdy-ai-foundation plugin

| System | Route | Auth | Last checked |
|---|---|---|---|
| **sturdy-ai-foundation plugin** (skills, guard hooks, agents) | Claude Code plugin, marketplace `sturdyai-stable` (public: `sturdyai/sturdy-ai#stable`) | your own `gh` login | {{DATE}} |

The plugin updates itself when auto-update is on for the `sturdyai-stable` marketplace. Sturdy Ai has no access to your repos, except admin on the company repo if you said yes during setup (see Partner access). Details: `os/references/updates-and-plugin.md`.
