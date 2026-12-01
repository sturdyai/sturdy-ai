---
name: make-post
description: Use when the artist says "make a post", "Instagram post for X", "carousel for X", "story for X", "caption for this painting", "what should I post this week", or wants social copy for a work, a commission or a studio moment. Writes the caption in their voice, picks a layout from their design system and chooses their real photographs. Never invents facts, never alters the work. Tags every image or film as real or AI and labels only posts that contain AI-made ones. NOT for collector emails (→ collector-reply).
---

# Make a post

Everything for one Instagram post, carousel or story set: words, layout, photographs. The artist reads it and posts it themselves.

**First read `os/context/artist.md`** (run `/sturdy-ai-artist:artist-setup` if missing), then `<voice>` and the work's entry in `<catalogue>`. Facts come from the catalogue and nowhere else.

## Their look
The reference is `design_system` in `artist.md`: open it when building layouts; never describe it from memory. No design system yet: say so, keep it plain (the work on a quiet paper ground, one serif typeface) and suggest making one.
Three layouts:
1. **Work on paper.** The whole work, uncropped, mounted on a paper ground, museum-label caption beneath (title in italics, year, status).
2. **Detail with caption band.** A close detail from a higher-resolution photograph, slim caption band below. For texture and mark-making.
3. **Commission card.** Text-led: who it was for, where it hangs, one line in their words. For announcements.
Stories: vertical frame, the work mounted on paper, one short line, a link sticker to `https://<site_domain><work_path>` once that page is live.

## Photographs: their real ones only
- Photographs of the real work from `<site_repo>/public/images/<slug>/` or originals they supply.
- **Never** generate, redraw, extend, recolour, filter or crop into the work. (A room or setting around it may be AI-made: see below.) Fit the post shape by mounting the whole work on paper.
- A "detail" must be a real high-resolution photograph of that area, never a zoomed low-resolution crop. Only a small file: say so and pick another layout.
- No photograph of the work: stop and ask. Never substitute a similar picture.
- Studio, sitting or exhibition photos only if they took or approved them; identifiable people only after checking.

## Steps
1. **What is being posted**: which work, which moment, which format. "What should I post this week?": three ideas from the catalogue (a finished work, a detail, a career story), each with why now. No calendar unless asked.
2. **Pull the facts** from the catalogue. Missing: leave it out or list it under "Questions for <first_name>".
3. **Pick the layout**, one line why.
4. **Write the caption** in their voice: first person; 2 to 5 sentences for a single post, one idea per carousel slide; their own published phrases, no invented feelings; thank people and places they already thank; a quiet invitation where right ("The story behind this painting is on my website"); no hard sell, hype words, prices or "link in bio"; 3 to 5 plain hashtags; at most one emoji and only if they use one. British English, no em dashes. Never name an assistant, automation or AI tool; the only AI mention is the label line below.
5. **Carousel**: slide by slide (1 the work on paper; 2 and 3 details or studies; last a commission card or story line), with the photo for each.
6. **Alt text** for every image: what is in the photograph and the title. No interpretation they have not given.
7. **Save** to `<brains.content>/outputs/posts/YYYY-MM-DD-<slug>.md` in the format below, then show it.

## Real or AI: tag every asset, label only the AI
Each image or film is **`real`** (their photograph, never altered, no label) or **`ai`** (an AI-made room, setting or film around their real, untouched photograph of the work, made elsewhere).
1. **No `ai` asset: no AI label and no AI line.** Do not mention AI.
2. **Any `ai` asset: label the post.** Upload steps tell them to switch on the platform's AI label (Instagram and Facebook label the whole post). Never suggest hiding it.
3. **Caption line**, last before the hashtags, in their voice, saying which parts are AI. Example: "Slide 1 is the painting. Slides 2 to 4 imagine it in new rooms (AI)."
4. **Corner tag** (default on, they can turn it off): a small unbranded "AI-imagined" tag on each `ai` slide in their design system's quiet style. Never on a `real` slide.
5. **No tool branding**: no tool name, logo or watermark anywhere. A file shows one: ask for the clean version.
6. Social only: their website and collector replies do not advertise AI.

## Output format
```
# Post: <work title>  (<single | carousel | story>)

Layout: <which, and why in one line>

Photos (tag each: real or ai)
1. <path> | real | (alt: <text>)
2. <path> | ai | AI-imagined corner tag: on | (alt: <text>)

Caption
<caption>

AI label (only if any asset is ai; otherwise: none, no AI in this post)
Which parts are AI: <e.g. slides 2 to 4>
Caption line: <the line>
Upload steps: switch on the platform's AI label. Clean files, no tool watermark: <yes | ask for a clean version>

Slides (carousel only)
1. <photo> | real or ai | <on-image text>

Story frames (story only)
1. <photo> | real or ai | <line> | link sticker: <url or "page not live yet">

Questions for <first_name>
- <anything missing, or "none">
```

## Rules
- They approve everything. Never post, schedule or message anyone.
- `sensitive_works`: no promotional posts unless they ask; show them the words first; keep to their published wording.
- Facts, names and titles exactly as catalogued. No prices or availability unless given for this post.
- The work is never altered. Label only what is AI-made. No AI tool branding anywhere.
