---
name: laptop-tidy
description: Use when the owner says "organise my laptop", "tidy my laptop", "sort out my files", "sort out my Mac", "my files are everywhere", "clear up my computer", "gather my files", or at first set-up. Reads all their home folders without changing anything, runs any add-on finder first (for example an artist's find-works), then proposes a plan that gathers everything else into the AIOS in-tray (raw/) and keeps private files local. Moves only after their yes, never deletes, logs every move so it can be undone. NOT for the light weekly Desktop and Downloads pass (→ weekly-tidy).
---

# Laptop tidy

Gather everything scattered across the owner's Mac into one place, safely. The in-tray is the AIOS folder `raw/`. Afterwards `/sturdy-ai-foundation:ingest` reads each item and files it in the right brain. **`raw/` ends empty.**

The owner approves before anything moves. Nothing is ever deleted. Every move is logged so it can be undone.

Run every command **from the AIOS folder** (the scripts use the current folder as the AIOS; or set `AIOS_ROOT`). Scripts live in this skill's folder:

```
T="${CLAUDE_PLUGIN_ROOT:-$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-foundation/*/ | sort -V | tail -1)}/skills/laptop-tidy"
```

## The three guardrails (built into the scripts, the watcher and `.gitignore`)
1. **Big files go to Drive.** `raw/` is uploaded to the owner's private GitHub repo within minutes (`os/bin/raw-sync.sh`). GitHub rejects files over 100 MB, so anything over 95 MB is skipped with "move it to Drive"; `raw/photos-export/` is never uploaded.
2. **Secrets never move; private papers only with their yes.** Passwords, key files and recovery codes stay exactly where they are: suggest a password manager. Bank, tax, ID, health and legal files never go into the in-tray; they go to `brains/personal/raw/` **only for the kinds they approve** (it is uploaded to their private repo: say so plainly).
3. **Move, never delete.** The only commands that change anything are `mkdir` and `mv -n`. The log is `os/tidy-log/moved.tsv`; `apply-moves.sh --undo` puts everything back.

**Protected folders.** The AIOS folder itself is never scanned or moved. Any other folder that must be left alone (a website repo, a client's project folder) goes on its own line in `os/context/protected-folders.txt`; the scripts skip any folder with that name. Ask at the start whether anything should be on that list.

All reports go to `os/tidy-log/<today>/`. They list private file names, so that folder stays on the Mac and is never uploaded.

## Steps

### 0. Say it plainly, then ask
- "I will look at file names, sizes and dates only. I won't open your files or move anything until you say yes."
- macOS may ask whether Claude may open Desktop, Documents, Downloads, Pictures, iCloud Drive: they choose **Allow** (or System Settings → Privacy and Security → Files and Folders).
- Ask where else files live: a USB or hard drive, Dropbox or Google Drive, the Photos app. Photos app: export first (**File → Export → Export Unmodified Original**) into `raw/photos-export`. A drive: add `--root "/Volumes/<name>"` to the scans. Online-only cloud files must be downloaded first (Finder → right-click → Download Now).

### Meanwhile: get to know them
Scans and previews take minutes, and the plan waits for a yes. If an add-on gives an interview skill (for example `/sturdy-ai-artist:studio-interview`), use the gaps for it, one question at a time, never holding up the tidy.

### 1. Add-on finders first
If an installed add-on has a finder for the owner's core material (for example `/sturdy-ai-artist:find-works` for an artist's paintings), run it first and wait until its plan is applied or skipped. Its moves are passed to step 3 with `--skip` so nothing is planned twice.

### 2. Read everything (read-only)
```
bash "$T/inventory.sh"
```
Tell them in plain words: how many files, how many photos, videos and documents, the fullest folders, duplicates, files changed this week (left alone), online-only files.

### 3. Propose the plan
```
bash "$T/classify.sh" os/tidy-log/<today>/inventory.tsv os/tidy-log/<today> [--skip <finder's proposed-moves.tsv>]
```
This makes `proposed-moves-rest.tsv` (what would go to the in-tray) and `left-in-place.tsv` (private, duplicates, installers, this week's files). The shipped rules sort by kind: `raw/photos`, `raw/video`, `raw/audio`, `raw/documents`, `raw/design`, `raw/other`.

Work out the upload size per in-tray folder and anything over 95 MB. Over about 2 GB in total: suggest the biggest photo and video folders stay out and go to Drive. Then go through the plan **by folder, not file by file**, and say what was held back and why.
- A group that clearly belongs together (invoices from one client, "press", "exhibition"): add a rule to the owner's own `os/tidy-log/rules.tsv` (same columns as `kind-rules.tsv`, for example `name<TAB>acme<TAB>raw/documents/acme`) and run `classify.sh` again. Rules are remembered.
- Never open documents to decide. Unclear: ask, or leave it in `raw/other`.
- Anything private that slipped through: add it to their rules with destination `LEAVE`.

### 4. They approve
Say how many files move, where, and how many stay and why. Name the private kinds found (finance, ID, health, legal, other) and ask for each: **"Shall I put these in your private folder on GitHub, or leave them where they are?"** Then: **"Shall I move these into your in-tray?"** Wait for a clear yes. Edit `proposed-moves-rest.tsv` to match any changes.

### 5. Dry run, then move
```
bash "$T/apply-moves.sh" os/tidy-log/<today>/proposed-moves-rest.tsv
```
Show the list. After their yes, run it again with `--apply`. Report: "Moved N files into your in-tray; they reach GitHub within a few minutes. Nothing deleted. To put everything back: `apply-moves.sh --undo`."

### 6. Then ingest
The in-tray is full: `/sturdy-ai-foundation:ingest` sorts it into the brains one batch at a time. If the brains do not exist yet, leave it and say so.

### 7. Record
One line in `os/decisions/log.md` ("Tidied the laptop on <date>: N files into the in-tray; private files left in place"). Remind them they can say **"organise my laptop"** again any time; `weekly-tidy` keeps Desktop and Downloads clear in between.

## Re-running
Safe at any time. Files already in the AIOS are skipped; a name that already exists at the destination stays put and is reported; `os/tidy-log/rules.tsv` carries what they taught it.

## Rules
- Read-only first, always. No move without a clear yes in this conversation.
- **Never delete, never overwrite, files only (never folders).** Destinations are only `raw/...` or `brains/personal/raw/...`.
- Never read inside files. Names, sizes and dates are enough.
- Never move anything out of the AIOS, a protected folder, the Photos library, `Library` folders or app bundles.
- Never send a private file to the in-tray, and never move a password, key or recovery-code file.
