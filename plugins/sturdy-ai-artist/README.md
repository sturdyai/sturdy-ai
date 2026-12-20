# Sturdy Ai · Artist

> **In plain words:** For working artists. It builds a page for each work with an NFC tag for collectors, finds the photographs of your works on your computer, drafts social posts that never alter the work, drafts replies to collectors and galleries, and interviews you about your studio.

**Tier:** Business add-on · **ID:** `sturdy-ai-artist` · **Version:** 0.1.6

## What it does

| Skill | What it does |
|---|---|
| `add-work` | Use when the artist says "add a work", "new painting page", "make a page for this painting", "here's a voice note for X", "turn this transcript into a page", "set up the tag for X", or hands over a photo plus a voice-note transcript. Tidies the transcript into the artist's own words, shows it for approval, builds the work page at /w/[slug] on their site, and gives the address to write onto the NFC tag. NOT for social posts (→ make-post). |
| `artist-setup` | Use once after installing the artist add-on, or when the owner says "set up the artist skills", "artist setup", "set up my studio settings", or another artist skill finds os/context/artist.md missing. Writes os/context/artist.md (name, sign-off, site, works catalogue, brains, design system, sensitive works, protected folders) that every sturdy-ai-artist skill reads, and moves any older in-repo copies of these skills out of the way. NOT for the core AIOS setup (→ /sturdy-ai-foundation:setup). |
| `collector-reply` | Use when an email, DM or message comes in from a collector, gallery, interior designer or buyer asking about a work, and the artist says "draft a reply", "reply to this enquiry", "someone's asked about a painting", "collector email", "answer this collector", or pastes an enquiry. Drafts a reply in the artist's voice from the works catalogue, asks for any missing detail, and saves it as a Gmail draft when Gmail is connected. Never sends. NOT for social captions (→ make-post). |
| `find-works` | Use when the artist says "find my paintings", "find the photos of my work", "gather my artwork photos", "where are the professional photographs", or as step one of laptop-tidy. Scans Desktop, Downloads, Documents, Pictures, iCloud Drive and any exported Photos folder for pictures and video (read-only), picks the likely photographs of their works, groups them by work, chooses the best file for each and proposes moves into raw/works/[work]/. Nothing moves until they say yes. Never deletes. NOT for tidying everything else (→ /sturdy-ai-foundation:laptop-tidy). |
| `make-post` | Use when the artist says "make a post", "Instagram post for X", "carousel for X", "story for X", "caption for this painting", "what should I post this week", or wants social copy for a work, a commission or a studio moment. Writes the caption in their voice, picks a layout from their design system and chooses their real photographs. Never invents facts, never alters the work. Tags every image or film as real or AI and labels only posts that contain AI-made ones. NOT for collector emails (→ collector-reply). |
| `studio-interview` | Use to get to know the artist one friendly question at a time: at first set-up while a laptop tidy is scanning or waiting, and whenever they say "ask me about myself", "get to know me", "interview me", "learn about my work", "tell you about my practice", "what else do you need to know about me". Asks about their practice, works, collectors, galleries, pricing, next year and what they hate doing, then files each answer in the right brain and in CLAUDE.md's "Who they are". Resumable, never repeats a question, never invents an answer. NOT for the core setup interview (→ /sturdy-ai-foundation:setup). |

## Needs

- **Required (installs with it):** [Sturdy Ai · Foundation](../sturdy-ai-foundation) (`sturdy-ai-foundation`), [Sturdy Ai · Business](../sturdy-ai-business) (`sturdy-ai-business`)
- **Usually installed together:** Sturdy Ai · Business. Many artists also add Sturdy Ai · Personal.
- **Stack:** the [standard stack](../sturdy-ai-foundation/skills/setup/templates/aios/os/references/recommended-stack.md)'s Core and Business layers (the website runs on Cloudflare Pages; Shopify, on its Watchlist, only if selling prints online), plus Instagram for posts.

## Install

```bash
claude plugin install sturdy-ai-artist@sturdyai-stable --scope project
```

The required plugins above come with it. Then say **"run setup"** if you have not already.

## More

Part of the [Sturdy Ai marketplace](../../README.md). Partners who run the client journey also install Sturdy Ai · Partner from its own private marketplace (`sturdyai/sturdy-ai-partner`, install `sturdy-ai-partner@sturdyai-partner-stable`; licensed partners only, ask team@sturdyai.uk).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
