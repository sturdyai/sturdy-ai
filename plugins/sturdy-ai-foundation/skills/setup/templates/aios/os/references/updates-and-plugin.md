# Updates and the sturdy-ai-foundation plugin

Your AIOS has two parts. Keep them apart in your head:

| Part | Lives in | Who changes it | Updates |
|---|---|---|---|
| **Logic**: skills, guard hooks, reviewer agents, the setup wizard | The `sturdy-ai-foundation` Claude Code plugin (marketplace `sturdyai-stable`) | Sturdy Ai | Automatic, once auto-update is on |
| **Yours**: CLAUDE.md, settings, `os/` notes, every brain | Your own GitHub repos | You and your Claude | Never touched by an update |

Sturdy Ai has **no access to your repos**. The plugin is the same for every client and holds no data of yours.

## Channel: stable

You install from the **stable** channel: `sturdyai/sturdy-ai#stable`, the marketplace named `sturdyai-stable` (your settings carry `"ref": "stable"`). Sturdy Ai changes and tests the plugins on the `latest` channel (`sturdyai/sturdy-ai#latest`, marketplace `sturdyai-latest`) first; only a tested release reaches stable, so an update never lands half-finished.

On claude.ai (Customize › Plugins › Add marketplace) enter the plain `sturdyai/sturdy-ai`: the box rejects `#stable`, and `stable` is the default branch, so plain is the stable channel. Latest is Claude Code only.

## Auto-update

Setup switches it on for you: your `.claude/settings.json` marks the `sturdyai-stable` marketplace with `"autoUpdate": true`. (Third-party marketplaces are off by default; that setting turns it on without any menu.)

- It runs in an interactive session, a random delay of up to ten minutes after your first message. The running session keeps the old version; you see `Plugin updated · Run /reload-plugins to apply`, and the next session loads it.
- The marketplace is public, so the background check needs no login. `gh auth setup-git` is still worth running once, so git never stops to prompt. Never put a token in a file.
- If you ever need to switch it by hand: `/plugin` → **Marketplaces** → `sturdyai-stable` → **Enable auto-update**.
- Without a GitHub SSH key, add `export CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` to `~/.zshrc`.

## Update by hand

```bash
claude plugin marketplace update sturdyai-stable
claude plugin update sturdy-ai-foundation@sturdyai-stable
```

Then restart Claude Code, or run `/reload-plugins`.

## What the plugin can't do

- It cannot ship `CLAUDE.md` or deny rules as live config. Setup wrote those into your repo once; they are yours to edit.
- Cloud sessions (claude.ai/code) do not load plugins from your Mac or from a repo's settings. Skills turned on in your claude.ai account do load there. See `os/references/cloud-environment.md`.

## If something breaks after an update

Run `claude plugin list` to see the installed version. Tell Sturdy Ai the version and what broke. Sturdy Ai can roll stable back to the last good release; then run the hand update above. You can also hold a version by asking Sturdy Ai to pin your marketplace to a tag.
