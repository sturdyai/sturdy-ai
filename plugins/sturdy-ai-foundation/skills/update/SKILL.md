---
name: update
description: Use on "update the plugin", "update sturdy-ai-foundation", "get the latest Sturdy Ai skills", "is my AIOS up to date". Checks the installed sturdy-ai-foundation plugin version, pulls a newer one from the sturdyai marketplace, and says what changed. NOT for pulling brain or repo changes (use sync). Never touches your repos, context or brains.
---

# Update: bring the sturdy-ai-foundation plugin up to date

The logic (skills, hooks, agents) lives in the plugin. Your CLAUDE.md, settings and brains are yours and are never touched by an update.

1. Show what is installed: `claude plugin list` (look for `sturdy-ai-foundation@sturdyai-stable`, its version and status).
   **Old marketplace:** anything ending `@sturdyai` (no `-stable`) is from before 10 Dec 2026, when the channels became `sturdyai/sturdy-ai#stable` (`sturdyai-stable`) and `#latest` (`sturdyai-latest`). Switch once (ask first): `claude plugin marketplace remove sturdyai`, `claude plugin marketplace add sturdyai/sturdy-ai#stable`, then install each plugin again as `<plugin>@sturdyai-stable` and update the keys in `.claude/settings.json` to match. The Foundation was also called `sturdy-ai` before then: install `sturdy-ai-foundation`. Commands are `/sturdy-ai-foundation:<skill>`. On claude.ai the marketplace is re-added as the plain `sturdyai/sturdy-ai` (the box rejects `#stable`; stable is the default branch).
2. Refresh the catalogue and update:
   ```bash
   claude plugin marketplace update sturdyai-stable
   claude plugin update sturdy-ai-foundation@sturdyai-stable
   ```
   `is already at the latest version` means nothing newer exists. Update every add-on from the same marketplace too (`claude plugin list` shows them, for example `claude plugin update sturdy-ai-artist@sturdyai-stable`).
3. Tell the owner to run `/reload-plugins`, or start a new session, to load it.
4. Check auto-update is on. `.claude/settings.json` should declare the `sturdyai-stable` marketplace with `"autoUpdate": true` and `"ref": "stable"` in its source. A marketplace named `sturdyai-latest` is the test channel: clients should be on `sturdyai-stable`. If a setting is missing, add it (ask first: it is a settings change). The other route is `/plugin` → Marketplaces → sturdyai-stable → Enable auto-update.
5. In the Claude desktop app, check the sidebar (`list_sections`): if it has no section per company plus `Personal` and `AIOS`, or a company section is on a short name rather than the company's full registered name, offer to set them up or rename them and file existing HQs and Missions into them (`/sturdy-ai-foundation:hq-and-missions` § Sidebar sections). Ask first.
6. If the owner's CLAUDE.md predates a new ritual or rule in the plugin, say so in one line and offer the edit. Never rewrite it unasked.

Explainer: `os/references/updates-and-plugin.md`.
