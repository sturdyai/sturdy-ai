---
created: 2026-12-15
type: reference
tags: [aios, team, onboarding, claude-plans]
status: live
---
# Team rollout: one company AIOS, many people

Plugin-owned: the weekly AIOS check refreshes this file, so edit it in the Foundation plugin, never in a repo.

**The rule:** the company repo stands alone. A new hire clones it, installs its plugins, and Foundation setup walks them through their personal side. Everything they need to work is in the repo (`CLAUDE.md`, `index.md`, `os/`, the brains). Each person keeps **their own** Claude seat, connectors, logins, Claude project and personal AIOS. Account instructions and Claude Desktop settings are personal only: no company rule lives there.

## What each plan gives you

| | Pro or Max (each person solo) | Team or Enterprise (one organisation) |
|---|---|---|
| Seat | Each person pays for their own account, on their work email | One seat each in the company's organisation, and it must include Claude Code (an Enterprise chat-only seat has no Code tab). Team allows SSO; SCIM provisioning, domain capture and audit logs are Enterprise only |
| Plugins in Claude Code (terminal, desktop Code tab, cloud sessions, scheduled tasks) | Each person adds the marketplace on their own account | An Owner pushes them to everyone with **server-managed settings** (below). Nobody clicks Install |
| Plugins in chat and Cowork | Each person adds the marketplace on their own account | Each person adds it on their own account. Org plugin sync needs a private marketplace repo, and ours is public, so it is not used for now |
| Cloud environment | Each person makes their own from `os/cloud-env/setup.sh` | An Owner makes one **shared environment** named after the company; everyone picks it |
| Claude project | Each person makes their own, attached to this repo | The same: a project belongs to one person and can't be shared. An Owner must have Projects turned on for the organisation |
| Connectors and tool logins | Each person connects with their own named login | The same. An Owner can limit which connectors exist (Organization settings › Connectors) |
| Repo access | The company's GitHub org adds each person as a member | The same |

Never a shared login, seat or API key between people.

## Owner setup, once (Team or Enterprise only)

Only an **Owner** (or Primary Owner) can do these: the Admin role can't open managed settings or Cloud environments. If Sturdy Ai does the setup for you, its partner seat needs Owner for the build only, removed at Adopt.

1. **Plugins for everyone.** claude.ai › Organization settings › Claude Code › Managed settings, paste (add the sector plugin if the company uses one):

   ```json
   {
     "extraKnownMarketplaces": {
       "sturdyai-stable": {
         "source": { "source": "github", "repo": "sturdyai/sturdy-ai", "ref": "stable" },
         "autoUpdate": true
       }
     },
     "enabledPlugins": {
       "sturdy-ai-foundation@sturdyai-stable": true,
       "sturdy-ai-business@sturdyai-stable": true
     }
   }
   ```

   Server-managed settings reach every member's Claude Code on every machine and in Anthropic-hosted cloud sessions; files on a Mac never reach the cloud. Members can't turn these plugins off. Check with `/status` (it names the managed source) and `/plugin`.
2. **Shared cloud environment.** claude.ai › Organization settings › Cloud environments › add one named after the company: paste `os/cloud-env/setup.sh`, network access **Limited** with the hosts the tools need. Company-wide keys go in as **network secrets** only, never as variables (every member's sessions read variables). Then Organization settings › Claude Code › Default environment › pick it. Leave personal environments on unless the company wants to lock domains down.
3. **Optional guard rails.** The same managed settings box can carry the deny rules from `.claude/settings.json` (so they hold in every repo) and `strictKnownMarketplaces` to allow only Anthropic's marketplace and ours. Don't put the company's working rules there: they live in `CLAUDE.md`, so they travel with the repo.

## New team member path (about 30 minutes)

1. **Your own accounts**: a work Google account on the company domain, your own Claude seat on that email (on Team or Enterprise the Owner invites you, or SCIM adds you and you sign in with SSO), a Chrome profile for it, your own GitHub login. Guide: `os/references/accounts-and-sign-in.md` § 0.
2. **Access**: an owner adds your GitHub login to the company's org (`gh api -X PUT orgs/<org>/memberships/<login> -f role=member`) and invites your work account to each tool in `os/connections.md` you need, at the least access that does the job.
3. **Plugins**: on Team or Enterprise they arrive by themselves in Claude Code. Otherwise, and for chat on any plan: claude.ai › Customize › Plugins › Add marketplace › `sturdyai/sturdy-ai`, Sync automatically on, then Install each plugin named in this repo's `.claude/settings.json` under `enabledPlugins`.
4. **Clone** the company repo into your AIOS folder: `gh repo clone <org>/<repo> ~/AIOS/<repo>`.
5. **Run setup** there ("run setup"): it sees the company repo and builds only your personal side (your personal AIOS, your account instructions, your Claude project for the company repo on the shared or your own environment, your connectors).
6. **First thread** in the company project: "Read CLAUDE.md, index.md and os/handoff.md, then tell me what's in flight."

Don't create scheduled tasks for the company: the ones in `CLAUDE.md` § Scheduled tasks already run.

## Leaving

An owner removes the person's Claude seat (SCIM does it on Enterprise), the GitHub org membership and every tool in `os/connections.md`, and rotates any company key they could read. Their personal AIOS stays theirs.

Sources (checked 15 Dec 2026): code.claude.com/docs/en/plugins/org, code.claude.com/docs/en/claude-projects, support.claude.com/en/articles/9797544, code.claude.com/docs/en/server-managed-settings, code.claude.com/docs/en/cloud-environments (Organization-shared environments), claude.com/docs/plugins/org-sync, claude.com/docs/plugins/admin.
