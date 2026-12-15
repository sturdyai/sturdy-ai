---
name: update
description: Use on "update the plugin", "update sturdy-ai-foundation", "get the latest Sturdy Ai skills", "is my AIOS up to date", or when the Weekly AIOS check scheduled task runs. Checks the installed plugin versions and pulls newer ones from the sturdyai marketplace; its weekly check audits the AIOS against the current standard, fixes structural drift and logs it. NOT for pulling brain or repo changes (use sync). Never touches your brains or CLAUDE.md.
---

# Update: bring the sturdy-ai-foundation plugin up to date

The logic (skills, hooks, agents) lives in the plugin. Your CLAUDE.md, settings and brains are yours and are never touched by an update.

1. Show what is installed: `claude plugin list` (look for `sturdy-ai-foundation@sturdyai-stable`, its version and status). **In the desktop app's Code tab the session runs the claude.ai account copy, not this one:** read the loaded version from `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`. If it is behind the stable catalogue, steps 2 to 3 won't change it; tell the owner to open Customize › Plugins › the plugin › ⋯ › **Check for updates**, then quit and reopen the desktop app and start a new session.
   **Old marketplace:** anything ending `@sturdyai` (no `-stable`) is from before 10 Dec 2026, when the channels became `sturdyai/sturdy-ai#stable` (`sturdyai-stable`) and `#latest` (`sturdyai-latest`). Switch once (ask first): `claude plugin marketplace remove sturdyai`, `claude plugin marketplace add sturdyai/sturdy-ai#stable`, then install each plugin again as `<plugin>@sturdyai-stable` and update the keys in `.claude/settings.json` to match. The Foundation was also called `sturdy-ai` before then: install `sturdy-ai-foundation`. Commands are `/sturdy-ai-foundation:<skill>`. On claude.ai the marketplace is re-added as the plain `sturdyai/sturdy-ai` (the box rejects `#stable`; stable is the default branch).
2. Refresh the catalogue and update:
   ```bash
   claude plugin marketplace update sturdyai-stable
   claude plugin update sturdy-ai-foundation@sturdyai-stable
   ```
   `is already at the latest version` means nothing newer exists. Update every add-on from the same marketplace too (`claude plugin list` shows them, for example `claude plugin update sturdy-ai-artist@sturdyai-stable`).
3. Tell the owner to run `/reload-plugins`, or start a new session, to load it.
3b. **Right plugins for this repo.** If this repo lacks one it should have (personal repo: Foundation and Personal, plus Work with an employer; company repo: Foundation, Business and any sector plugin, as in setup Step 4.1b), name it and offer `claude plugin install <plugin>@sturdyai-stable --scope project` (ask first). Name each one; never rely on dependencies. After any install, check `.claude/settings.json` still has `"autoUpdate": true` on `sturdyai-stable` (the CLI can drop it) and put it back if missing.
4. Check auto-update is on. `.claude/settings.json` should declare the `sturdyai-stable` marketplace with `"autoUpdate": true` and `"ref": "stable"` in its source. A marketplace named `sturdyai-latest` is the test channel: clients should be on `sturdyai-stable`. If a setting is missing, add it (ask first: it is a settings change). The other route is `/plugin` → Marketplaces → sturdyai-stable → Enable auto-update.
5. Personal repo only (desktop habits never go in a company repo): in the Claude desktop app, check the sidebar (`list_sections`): if it has no section per company plus `Personal` and `AIOS`, or a company section is on a short name rather than the company's full registered name, offer to set them up or rename them and file existing HQs and Missions into them (`/sturdy-ai-foundation:hq-and-missions` § Sidebar sections). Ask first.
6. If the owner's CLAUDE.md predates a new ritual or rule in the plugin, say so in one line and offer the edit. Never rewrite it unasked. The current template is `${CLAUDE_PLUGIN_ROOT}/skills/setup/templates/aios/CLAUDE.md.tmpl`; a CLAUDE.md that fails the stand-alone check (Weekly step 4c) gets the missing sections offered one at a time, filled from the repo's own files.


## Weekly AIOS check (scheduled task, unattended)

A small client-facing maintenance job: audit, fix drift, log. Nothing else (no brain sweeps, no briefs). Runs weekly in each AIOS repo's cloud environment (setup creates it once; prompt in `os/ROUTINES.md` § 3). Nobody is there to say yes, so it fixes only what the standard owns and lists the rest. It is **idempotent**: running it twice changes nothing the second time, and it never adds a marketplace, installs a plugin or creates anything that could duplicate.

1. **Auto-update still on (check only).** Plugin updates already happen by themselves (Claude Code auto-update, claude.ai Sync automatically), so this job runs no update commands. Just note the Foundation version loaded (`${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`; this is the claude.ai account copy, the same one the desktop Code tab runs). If it is behind the stable catalogue's version, log one suggestion: Customize › Plugins › the plugin › ⋯ › Check for updates. Then confirm `.claude/settings.json` still has `"autoUpdate": true` on `sturdyai-stable` (step 3 fixes it if not). Never `marketplace add`, never `install`.
2. **Checks.** From the repo root: `bash "${CLAUDE_PLUGIN_ROOT}/skills/setup/scripts/verify-setup.sh"` (ignore FAILs that only a Mac can pass, such as an unclean tree before your own commit), then `/sturdy-ai-foundation:audit`.
3. **Fix drift itself**, only in what the standard owns:
   - `.claude/settings.json`: on the **existing** `sturdyai-stable` entry, set `"autoUpdate": true` and `"ref": "stable"` if either is off; add any deny rule from `${CLAUDE_PLUGIN_ROOT}/skills/setup/templates/aios/claude-settings.json.tmpl` that is missing. Never add a marketplace entry, never remove or weaken a rule the owner added. No `sturdyai-stable` entry, or old names (`@sturdyai`, plugin `sturdy-ai`): log a suggestion, change nothing.
   - Missing standard files (a missing `os/` file or a brain's missing `index.md`, `log.md`, `wiki/`, `raw/`, `outputs/`): add from the templates. Never overwrite an existing file.
   - Reference docs under `os/references/` that ship in the templates and hold no `{{…}}` placeholders: replace with the plugin's current copy when they differ. They are plugin-owned.
4. **Never edit** `CLAUDE.md`, `BRAINS.md`, `index.md`, `os/connections.md` rows, anything under `brains/`, or any secret. Drift there goes in the log as a suggestion for the owner's next session.
4a. **Voice refresh (when due).** If `os/references/voice.md` has a `refreshed:` date 28 or more days old, run `/sturdy-ai-foundation:voice` Mode 3 (Refresh). It changes only the learned sections of that one file; no mail route means log "voice refresh skipped" and move on. `voice.md` is the owner's data, never a plugin-owned reference doc: step 3 never replaces it.
4b. **Stack check (suggest only).** Compare the tools in `os/connections.md` with `os/references/recommended-stack.md`. A tool the stack now replaces, or a slot the stack fills that has no tool, goes in the log as one suggestion line. Never switch or connect anything.
4c. **Stand-alone check (suggest only).** The hire test: could a new hire work from this repo alone? `CLAUDE.md` should cover the area (what it is, who owns it), its brains, tools (`os/connections.md`), cloud environment and key prefix, scheduled tasks, rules, shipping, a `**Design system: <name>, applies to every artifact.**` line naming its paired design system, and a `## New here` section. A company repo's `CLAUDE.md`, `BRAINS.md` or `index.md` should not point to anyone's personal repo or tell Claude to rely on account instructions. Log one suggestion line per gap; never edit those files.
5. **Ship.** Push only the files you changed with the `push` skill (grep them for secrets first; abort on a match). Append one dated entry to `os/maintenance-log.md` (create it if missing): versions, checks passed or failed, what you fixed, suggestions. Then push that too. If nothing changed, log "no drift".

Explainer: `os/references/updates-and-plugin.md`.
