---
name: add-work
description: Use when the artist says "add a work", "new painting page", "make a page for this painting", "here's a voice note for X", "turn this transcript into a page", "set up the tag for X", or hands over a photo plus a voice-note transcript. Tidies the transcript into the artist's own words, shows it for approval, builds the work page at /w/[slug] on their site, and gives the address to write onto the NFC tag. NOT for social posts (→ make-post).
---

# Add a work page

Three things become one finished page: **a title, a photo and a voice-note transcript.** The page is the story behind one work; a collector taps the NFC tag on the back and it opens.

**First read `os/context/artist.md`** (run `/sturdy-ai-artist:artist-setup` if it is missing). Below, `<site_repo>`, `<catalogue>`, `<voice>`, `<site_domain>` and `<work_path>` are its values. Then read `<voice>` and `<catalogue>`. If the work is already catalogued, use its year, medium, size and status: never ask again for what is known.

## Where the site lives
The website is its own repo, cloned inside the AIOS at `<site_repo>` (git-ignored by the AIOS). All commands below run from inside it. If `site_repo` is blank or missing, stop and ask where it is. Never create a new one.

## What to collect
1. **Title** (ask if missing).
2. **Photo**: JPG, PNG or HEIC, straight-on. An angled phone photo: say so and ask for a better one. Never crop, filter or recolour.
3. **Transcript**: pasted text or a text file. Only audio: ask them to paste the phone's transcript (Voice Memos can transcribe), or ask what they said.
4. Optional, only if given: year, medium, size in cm (height x width), status. **Never guess.** Unknown fields show a marked placeholder such as `[Medium]`.

## Steps

### 1. Pick the slug
Lowercase the title; spaces and punctuation to single hyphens; keep a-z, 0-9 and hyphens. "Study for a Portrait" → `study-for-a-portrait`.
- If `content/works/<slug>.md` exists in the site, **stop and ask**. Never overwrite a page, never change an existing slug (tags are locked to `<work_path>`).
- Say the slug becomes permanent once a tag is locked.

### 2. Tidy the transcript into their own words
A **light edit only**:
- Remove filler and false starts (um, uh, "you know", filler "like", repeats).
- Fix obvious transcription slips; add punctuation and paragraph breaks.
- Keep their phrasing, order and first person. Do not polish it into prose.
- **Add nothing**: no fact, adjective, date, name, place or feeling not in the transcript. Do not summarise.
- Plain paragraphs, no headings, no bullets, no em dashes.
- Lines marked `*** SAMPLE TEXT ... ***` are demo scaffolding: see Demo mode.

### 3. Write the draft page
Create `content/works/<slug>.md` in the site (use `content/works/_template.md` there as the guide):

```
---
title: <Title>
slug: <slug>
year: <only if known>
medium: <only if known>
size_cm: <only if known, e.g. 76 x 56>
status: <only if known>
image: main.jpg
added: <today, YYYY-MM-DD>
words_approved: false
---
<the tidied transcript>
```

### 4. Put the photo in place
```
mkdir -p public/images/<slug>
sips -s format jpeg -s formatOptions 80 -Z 1500 "<photo path>" --out public/images/<slug>/main.jpg
```

### 5. Build the preview
Use the site's own build and preview commands (its README; for the Sturdy Ai site starter: `node build.mjs`, then `node serve.mjs`). Check the slug is built with no error. The preview stays on this Mac.

### 6. Approval gate: they read every word
Show the tidied text in full, say in one line what was removed, list the placeholder fields, then ask:

> Are these your words? Say "approved", or tell me exactly what to change.

Apply changes **literally**. Go no further until they say approved; "looks fine, I think" is not approval: ask once more.

### 7. Publish
Only after approval: set `words_approved: true`, build again, then publish with the route recorded in `os/connections.md` (row: Website). **No publish route recorded: say "The page is built and approved, but not live yet." Never pretend it is live.** Open the live address before any tag is written.

### 8. The NFC tag address
```
Write onto the tag:  https://<site_domain><work_path with the slug>
```
(Demo: the local preview address for testing only, never on a real tag.) Tag steps for an iPhone:
1. NFC Tools → **Write** → **Add a record** → **URL/URI**; paste the address; **OK** → **Write**; hold the top of the phone to the tag.
2. Tap the tag to test that the page opens.
3. Only when the page is live and the slug final: **Other** → **Lock tag** (cannot be undone).
4. Stick it on the back in the signature corner, not on metal. Test through the frame.

### 9. Keep the catalogue in step
Update the work's entry in `<catalogue>` (add it if new): slug, year, medium, size, status as known, `Photos: yes`, and a short story line **quoted from their approved words**.

## Demo mode
Transcript has `*** SAMPLE TEXT ***` markers, or it is a demo: do steps 1 to 6 only; never set `words_approved: true`, publish or write a real tag; offer the site's remove command (starter: `node scripts/remove-work.mjs <slug>`); keep it out of the catalogue.

## Rules
- Never put words in the artist's mouth. No invented story, medium, size, year or price.
- No prices on any page. The page never mentions AI, tags, assistants or technology.
- A work is one `.md` file plus a photo folder: never edit the build or CSS to add one.
- Nothing goes live without their "approved".
