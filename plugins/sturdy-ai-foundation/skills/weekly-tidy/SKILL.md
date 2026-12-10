---
name: weekly-tidy
description: Use when the owner says "weekly tidy", "tidy now", "tidy my desktop", "tidy my downloads", "my desktop is a mess", "clear up my Mac", or when the weekly scheduled task runs. The light repeat of laptop-tidy: looks only at Desktop and Downloads, proposes moving what has piled up into the AIOS in-tray (raw/), and moves it only after their yes. Never deletes. NOT for the first big tidy of the whole Mac (→ laptop-tidy).
---

# Weekly tidy

The small weekly pass that keeps the Mac organised after the big one. Same scripts and guardrails as `laptop-tidy`, but only **Desktop and Downloads**.

> **First time?** Run `laptop-tidy` first. This skill keeps it tidy afterwards.

- Loose files go to the in-tray `raw/`; `/sturdy-ai-foundation:ingest` files them later and `raw/` ends empty.
- **Private files** (bank, tax, ID, health, legal, passwords) never go to the in-tray: they stay put, with a note.
- Files changed in the last 7 days are left alone.
- Never deletes, never overwrites; every move is logged in `os/tidy-log/moved.tsv` and can be undone.

Run from the AIOS folder. Scripts: `T="${CLAUDE_PLUGIN_ROOT:-$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-foundation/*/ | sort -V | tail -1)}/skills/laptop-tidy"`.

## Steps (in conversation)
1. **Look first:**
   ```
   D=os/tidy-log/weekly-$(date +%Y-%m-%d)
   bash "$T/inventory.sh" --root ~/Desktop --root ~/Downloads --out $D
   bash "$T/classify.sh" $D/inventory.tsv $D
   ```
   Say in plain words how many files are waiting, what kind, what was held back and why. Mention anything that looks important (a contract, a recent shoot, a file called "final") so they can keep it where it is. Do not open files.
2. **Ask:** "Shall I move these into your in-tray?" Wait for a clear yes. They can drop any file first.
3. **Move** after the yes, dry run first:
   ```
   bash "$T/apply-moves.sh" $D/proposed-moves-rest.tsv
   bash "$T/apply-moves.sh" $D/proposed-moves-rest.tsv --apply
   ```
   Report "Moved N files. Nothing deleted. To put everything back: `apply-moves.sh --undo`."
4. If the in-tray now has things in it, offer `/sturdy-ai-foundation:ingest`.
5. To put something back: `--undo`, or `mv -n` that one file after showing exactly what you will do.

## As a scheduled task
A scheduled run cannot wait for a yes, so it **only does step 1** and saves the plan, then says: "N files are ready to tidy. Open Claude and say 'tidy now' to move them." It never uses `--apply`. Only if the owner later asks for it to run by itself, add the apply step to the scheduled prompt and record that in `os/decisions/log.md`.

**Set it up:** in Claude Desktop ask "Schedule weekly-tidy every Monday at 8am", with the prompt: *Run the weekly-tidy skill as a scheduled task: do step 1 only (look and plan), never apply. Tell me how many files are waiting.* Working folder: the AIOS. Use **Run now** once to check. The Mac must be awake with Claude Desktop open; macOS asks once for Desktop and Downloads access (**Allow**).

## Rules
- Never run `rm`, `rmdir`, `trash`, or empty the Bin. Files only are moved.
- Nothing outside Desktop and Downloads unless they name another folder.
- Never apply without a clear yes in this conversation (or a recorded decision).
- Never read file contents.
