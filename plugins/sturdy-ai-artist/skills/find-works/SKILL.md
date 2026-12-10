---
name: find-works
description: Use when the artist says "find my paintings", "find the photos of my work", "gather my artwork photos", "where are the professional photographs", or as step one of laptop-tidy. Scans Desktop, Downloads, Documents, Pictures, iCloud Drive and any exported Photos folder for pictures and video (read-only), picks the likely photographs of their works, groups them by work, chooses the best file for each and proposes moves into raw/works/[work]/. Nothing moves until they say yes. Never deletes. NOT for tidying everything else (→ /sturdy-ai-foundation:laptop-tidy).
---

# Find works: the photo finder

Goal: find the photographs of the artist's works, choose the best file for each, and gather them into the in-tray `raw/works/<work>/` with a draft list of the works. They approve before anything moves. It is **step one of `/sturdy-ai-foundation:laptop-tidy`** and also runs on its own. Then `/sturdy-ai-foundation:ingest` gives the studio brain a page per work.

**First read `os/context/artist.md`** (run `/sturdy-ai-artist:artist-setup` if missing). Run every command from the AIOS folder:

```
F="${CLAUDE_PLUGIN_ROOT:-$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-artist/*/ | sort -V | tail -1)}/skills/find-works"
T="$(ls -d ~/.claude/plugins/cache/sturdyai/sturdy-ai-foundation/*/ | sort -V | tail -1)skills/laptop-tidy"   # the mover lives in the core plugin
export WORKS_CATALOGUE="<catalogue from artist.md>"
```

Use the scripts; never improvise file moves. Reports go to `os/tidy-log/<today>/photos/`, which lists private file names and is **never uploaded**.

## Before you start (one line each)
- "I will look at file names, sizes and camera details first. I will not move anything until you say yes."
- macOS may ask for access to Desktop, Downloads, Documents, Pictures, iCloud Drive: **Allow**.
- Ask **where the professional photos are**: Photos app → **File → Export → Export Unmodified Original** into `raw/photos-export`; a USB or drive → add `--root "/Volumes/<name>"`; cloud folders → download online-only files first.

## Steps

### 1. Scan (read-only)
```
bash "$F/scan.sh"
```
Add `--root "<folder>"` per extra place. Report: how many pictures, how many likely artwork photos, where, any "shoots" (many shots from one professional camera on one day), duplicates, online-only files. Zero or tiny: ask again where they are.

### 2. Look at the best guesses
```
bash "$F/thumbs.sh" os/tidy-log/<today>/photos/candidates.tsv 120
```
Small previews only (originals untouched). Read them in batches of about 25, in number order (next batch: `thumbs.sh <list> 120 121`), until the works are found or candidates (score 5+) run out.

Look for **a work photographed whole and straight-on**, even light, little glare. Several shots of one work (frame, detail, signature, studies) are `alt` or `detail`, not extra works. Skip people, family, holidays, screenshots, documents and anything private: do not describe them.

Ask them to name the works: `open os/tidy-log/<today>/photos/thumbs`. Titles come from the catalogue, the file name or their words. **Never invent a title**: unnamed works are `untitled-01`, `untitled-02`, flagged.

### 3. Best file for each work
In order: straight-on and whole, sharp, even light, professional camera or TIFF, then largest. Never a phone snap if a professional photo exists. Never crop, filter or recolour.

### 4. Write the plan (same dated folder)
**`proposed-moves.tsv`**: tab-separated, no header: full path, destination, note (`best`, `alt`, `detail`, `video`). Destination `raw/works/<slug>` (slug rule as in `add-work`; use the catalogue's slug if there is one). Only files that belong to a work; everything else stays put for the laptop tidy.

**`works-list-draft.md`**:

| # | Title | Slug | Year | Size (cm) | Medium | Best file | Other files | Check |
|---|---|---|---|---|---|---|---|---|

Year, size and medium only from the catalogue or from them. **A photo's date is not the work's year.** Doubts go in Check.

### 5. Show and wait
How many works, how many files would move, the doubtful ones; show the draft list; ask **"Shall I move these into your in-tray?"** Wait for a clear yes; edit both files to match their changes.

### 6. Dry run, then move
```
bash "$T/apply-moves.sh" os/tidy-log/<today>/photos/proposed-moves.tsv
```
Show the list; after their yes, again with `--apply`. Report: "Moved N files into M works. Nothing deleted. To put everything back: `apply-moves.sh --undo`." The watcher uploads `raw/works/` to their private repo within minutes; over 95 MB is skipped (Drive), `raw/photos-export/` never uploads.

### 7. Record
Add each new work to the catalogue (slug, year, medium, size, status, photos `raw/works/<slug>/`), unknowns `[ask the artist]`. Then carry on with `/sturdy-ai-foundation:laptop-tidy`, passing this plan with `--skip`, then `/sturdy-ai-foundation:ingest`.

## Rules
- The scan is read-only. Nothing moved, renamed, edited or deleted without a clear yes in this conversation.
- **Move only, never delete**: `mkdir` and `mv -n`, logged in `os/tidy-log/moved.tsv`, undoable.
- Never touch the AIOS, a protected folder (`os/context/protected-folders.txt`) or the Photos library.
- Look only at small previews of likely artwork. Read no documents or messages. Nothing uploaded anywhere else.
- Works are shown only as real photographs: never generated, cropped, filtered or recoloured.
