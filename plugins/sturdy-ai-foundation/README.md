# Sturdy Ai · Foundation

> **In plain words:** The base every Sturdy Ai pack sits on. It sets up your AIOS, a Claude Code workspace of "brains" (organised notes) and skills, and keeps it in sync and tidy. Guard hooks stop secrets being read by accident, and reviewer agents check a draft before you see it. Install it first, then say "run setup".

**Tier:** Foundation · **ID:** `sturdy-ai-foundation` · **Version:** 0.3.62

## What it contains

Plugin ID: `sturdy-ai-foundation`.

Skills, guard hooks and reviewer agents for a Sturdy Ai AIOS. Say **"run setup"** (`/sturdy-ai-foundation:setup`) in an empty folder to build one.

| Part | What it is |
|---|---|
| `skills/setup` | Fresh-install wizard: interview, one private AIOS repo per area (personal, each company) with its brains inside, CLAUDE.md and settings, tools, in-tray watcher, one Claude project and cloud environment per repo. **Join mode** for a new team member: builds only their personal side beside the company repo they cloned |
| `skills/` | `sync` `save` `ingest` `push` `session-handoff` `connect` `update` `audit` `level-up` `insights` `lint` `brain-compact` `model-picker` `browser-pick` `hq-and-missions` `panel-review` `voice` `laptop-tidy` `weekly-tidy` `contact-format` and the Obsidian trio |
| `hooks/` | SessionStart catch-up of the AIOS and every brain (`safe-ff.py`) and handoff load; PreToolUse guard that blocks reading secrets files through Bash |
| `agents/` | `reviewer-beginner`, `reviewer-skeptic`, `reviewer-audience`, `evidence-checker` |
| `scripts/` | The hook scripts, `push-paths.sh`, `safe-ff.py` |

## Rolling out to a team

Each company repo's `CLAUDE.md` stands alone: it is the whole briefing for a new hire (the business, brains, tools, environment and keys, scheduled tasks, rules, how to ship) and ends with a short **New here** path. A new team member clones the company repo, installs its plugins and says "run setup"; setup builds only their personal side. Everyone keeps their own Claude seat, connectors, logins and project; account instructions stay personal.

- **Pro or Max:** each person adds the marketplace on their own account and makes their own cloud environment from the repo's setup script.
- **Team or Enterprise:** an Owner can push the plugins to everyone's Claude Code with server-managed settings and make one organisation-shared cloud environment. Steps and the managed-settings JSON: `skills/setup/templates/aios/os/references/team-rollout.md` (copied into every AIOS as `os/references/team-rollout.md`).

## Add-ons per vertical

Vertical add-ons live in the same marketplace and depend on this plugin: `sturdy-ai-artist` today. Install one with `claude plugin install <add-on>@sturdyai-stable --scope project`. Client details never go in any plugin; they live in the client's own repo.

## Install and update

```bash
claude plugin marketplace add sturdyai/sturdy-ai#stable   # the stable channel (marketplace sturdyai-stable): the tested release
claude plugin install sturdy-ai-foundation@sturdyai-stable
claude plugin update sturdy-ai-foundation@sturdyai-stable   # later, to update by hand
```

On claude.ai (Customize › Plugins › Add marketplace) enter the plain `sturdyai/sturdy-ai`: the box rejects `#stable`, and `stable` is the default branch, so plain is the stable channel. Latest is Claude Code only. The account install also reaches the desktop app's Code tab; the commands above are for Claude Code in a terminal.

The marketplace is public (source-available, PolyForm Shield): no access invite needed. `hooks/` guard is best-effort, a safety net and not a security boundary; the deny rules the wizard writes are the primary control.

Nothing here is specific to one client. A plugin cannot ship CLAUDE.md or deny rules as live config, so the wizard writes those into the client's own repo.


This plugin also holds `pack-builder`, a light skill for creating new packs that follow the naming, layer and generic-examples rules.

## Needs

- Nothing: this is the base.
- **Usually installed together:** Any Area (Business, Work or Personal) and any add-on.

## Install

```bash
claude plugin install sturdy-ai-foundation@sturdyai-stable --scope project
```

The required plugins above come with it. Then say **"run setup"** if you have not already.

## More

Part of the [Sturdy Ai marketplace](../../README.md). Partners who run the client journey also install Sturdy Ai · Partner from its own private marketplace (`sturdyai/sturdy-ai-partner`, install `sturdy-ai-partner@sturdyai-partner-stable`; licensed partners only, ask team@sturdyai.uk).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
