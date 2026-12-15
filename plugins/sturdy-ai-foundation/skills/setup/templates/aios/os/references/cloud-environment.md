# Cloud environment (Claude projects, claude.ai/code and cloud scheduled tasks)

Docs: https://code.claude.com/docs/en/cloud-environments and https://code.claude.com/docs/en/plugins/install (checked 10 Dec 2026).

**The rule: one AIOS repo = one Claude project = one cloud environment.** The personal repo pairs with a "Personal" environment, each company repo with an environment named after the company. An environment holds only that repo's keys (its prefix, e.g. `ABC_`). A cloud scheduled task runs in the environment of the repo it serves.

A cloud session clones the attached repos from GitHub into a fresh Linux VM. What carries over:

| Yes | No |
|---|---|
| `CLAUDE.md`, `.claude/settings.json` deny rules, `.claude/skills/` and every brain in the attached repos | Your Mac's keychain, CLI logins, local key file and MCP logins |
| Plugins **added to your claude.ai account** at claude.ai/customize/plugins (start a new session after adding) | A marketplace listed only in a repo's `extraKnownMarketplaces`: a cloud session does not add it, so `enabledPlugins` alone is not enough |
| Connectors added on claude.ai | `.mcp.json` servers |
| The environment's setup script, its variables and its network secrets | Repo hooks in project threads: deny rules still apply, hooks may not run, so keep cloud connectors read or draft scoped |

So: add the marketplace on claude.ai once (Add marketplace › the plain `sturdyai/sturdy-ai`: the box rejects `#stable`, and the plain name is the stable channel), install `sturdy-ai-foundation` from it, and every cloud session and scheduled task gets the shared skills.

## Setup, once per repo

1. claude.ai/code → environment picker → **New environment**, named after the repo's area (Personal, the company name).
2. **Setup script:** paste `os/cloud-env/setup.sh` from this repo. It installs the CLIs you chose and nothing secret. Keep it under about five minutes so the cache can build.
3. **Secrets** go in the environment dialog as variables or network secrets, never in the script (the script is plain text and the cache snapshots the disk). Only this repo's prefix.
4. **Claude project:** create one for this repo (claude.ai → Code → New project), attach this repo, pick this environment, add this repo's Mac folder under Your computer, and paste `os/context/claude-project-instructions.md` (Goal line into General, the rest into Memory → Project instructions). Creating a project may ask you to verify your device: you do that click. All work in this area then runs in this project: one thread per task, titled by its goal, resolved when done.
4b. **Colleagues:** environments and projects are personal to each Claude account, so each person makes their own project, and their own environment from the same `os/cloud-env/setup.sh`. On Team or Enterprise an Owner can make one organisation-shared environment instead (it shows under **Organization** in everyone's picker; its keys go in as network secrets, never variables). `os/references/team-rollout.md`.
5. **Cross-area work** (a morning brief that reads every area): attach the extra repos; they clone as siblings (`../<repo>/`).
