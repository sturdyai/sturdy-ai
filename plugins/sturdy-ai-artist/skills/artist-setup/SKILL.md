---
name: artist-setup
description: Use once after installing the artist add-on, or when the owner says "set up the artist skills", "artist setup", "set up my studio settings", or another artist skill finds os/context/artist.md missing. Writes os/context/artist.md (name, sign-off, site, works catalogue, brains, design system, sensitive works, protected folders) that every sturdy-ai-artist skill reads, and moves any older in-repo copies of these skills out of the way. NOT for the core AIOS setup (→ /sturdy-ai-foundation:setup).
---

# Artist setup

Every skill in this add-on reads **`os/context/artist.md`** first. This writes it, once. Nothing about the artist ever goes in the plugin: it lives here, in their own repo.

## 1. Gather what is already known
Read `BRAINS.md`, `CLAUDE.md`, `os/context/` and `os/connections.md`. Fill every field you can from them. Ask only for what is missing, one question at a time, in plain words.

## 2. Write `os/context/artist.md`

```
---
type: config
artist_name: <full name as signed and published>
first_name: <what they sign emails with>
sign_off: "Best wishes,"
site_domain: <their domain, e.g. example.com; blank until the site is live>
work_path: /w/<slug>
site_repo: <path to the website repo inside the AIOS, e.g. os/workspace/<site-repo>; blank if none>
catalogue: <path to the works catalogue, e.g. os/context/works-catalogue.md>
voice: <path to their voice notes, e.g. os/context/voice.md>
design_system: <their design system artifact URL or folder; blank if none yet>
brains:
  studio: <brain folder for the works and practice>
  business: <brain folder for collectors, galleries, pricing>
  content: <brain folder for social and posts>
  personal: brains/personal
sensitive_works: [<series or works that are never sold or promoted without asking>]
---
# Artist settings
Read by every sturdy-ai-artist skill. Change a value here, never in the plugin.
```

- Paths are relative to the AIOS folder. Check each exists; say which do not.
- `sensitive_works`: ask "Is there any work or series I should never sell or promote without asking you first?" Record their words.

## 3. Protected folders
Add the website repo's folder name (and any other folder they name) to `os/context/protected-folders.txt`, one name per line, so tidies and scans never touch it.

## 4. Old in-repo copies
If `.claude/skills/` holds skills with the same names as this add-on's (`add-work`, `find-works`, `make-post`, `collector-reply`, `studio-interview`), compare each with the plugin version. Move anything specific to this artist that the plugin version lacks into `artist.md` or the right brain page, show the owner what moved, and only after their yes delete the repo copy (git keeps the history). Same for `laptop-tidy` and `weekly-tidy`, which now come from the core plugin.

## 5. Commit
Commit and push `os/context/artist.md`, `os/context/protected-folders.txt` and any removed skill folders with `/sturdy-ai-foundation:push` (list the paths). Say in one line what is set and what is still blank.
