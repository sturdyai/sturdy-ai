---
name: update
description: Use on "update the plugin", "update sturdy-ai-foundation", "get the latest Sturdy Ai skills", "is my AIOS up to date". Checks the installed sturdy-ai-foundation plugin version, pulls a newer one from the sturdyai marketplace, and says what changed. NOT for pulling brain or repo changes (use sync). Never touches your repos, context or brains.
---

# Update: bring the sturdy-ai-foundation plugin up to date

The logic (skills, hooks, agents) lives in the plugin. Your CLAUDE.md, settings and brains are yours and are never touched by an update.

1. Show what is installed: `claude plugin list` (look for `sturdy-ai-foundation@sturdyai`, its version and status).
   **Old ID:** `sturdy-ai@sturdyai` is the Foundation's ID before 10 Dec 2026. The marketplace's `renames` map moves it to `sturdy-ai-foundation@sturdyai` by itself (settings keys included) once the catalogue refreshes; if the old ID still shows after `claude plugin marketplace update sturdyai` and `/reload-plugins`, uninstall it and install `sturdy-ai-foundation@sturdyai`. Commands change from `/sturdy-ai:<skill>` to `/sturdy-ai-foundation:<skill>`.
2. Refresh the catalogue and update:
   ```bash
   claude plugin marketplace update sturdyai
   claude plugin update sturdy-ai-foundation@sturdyai
   ```
   `is already at the latest version` means nothing newer exists. Update every add-on from the same marketplace too (`claude plugin list` shows them, for example `claude plugin update sturdy-ai-artist@sturdyai`).
3. Tell the owner to run `/reload-plugins`, or start a new session, to load it.
4. Check auto-update is on. `.claude/settings.json` should declare the `sturdyai` marketplace with `"autoUpdate": true` and `"ref": "stable"` in its source. A marketplace added plainly (`sturdyai/sturdy-ai`, no ref) is fine: every plugin in it is pinned to the stable branch, so no re-add is needed. If a setting is missing, add it (ask first: it is a settings change). The other route is `/plugin` → Marketplaces → sturdyai → Enable auto-update.
5. In the Claude desktop app, check the sidebar (`list_sections`): if it has no section per company plus `Personal` and `AIOS`, or a company section is on a short name rather than the company's full registered name, offer to set them up or rename them and file existing HQs and Missions into them (`/sturdy-ai-foundation:hq-and-missions` § Sidebar sections). Ask first.
6. If the owner's CLAUDE.md predates a new ritual or rule in the plugin, say so in one line and offer the edit. Never rewrite it unasked.

Explainer: `os/references/updates-and-plugin.md`.
