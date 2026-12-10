---
name: studio-interview
description: Use to get to know the artist one friendly question at a time: at first set-up while a laptop tidy is scanning or waiting, and whenever they say "ask me about myself", "get to know me", "interview me", "learn about my work", "tell you about my practice", "what else do you need to know about me". Asks about their practice, works, collectors, galleries, pricing, next year and what they hate doing, then files each answer in the right brain and in CLAUDE.md's "Who they are". Resumable, never repeats a question, never invents an answer. NOT for the core setup interview (→ /sturdy-ai-foundation:setup).
---

# Studio interview

Get to know the artist properly, a little at a time, so their assistant stops asking the same things. A plain-English interview written for a painter or maker.

**First read `os/context/artist.md`** (run `/sturdy-ai-artist:artist-setup` if missing). In `questions.md`, `studio`, `business`, `content` and `personal` mean the brain folders listed under `brains:` there.

## The rules
1. **One question at a time.** Ask, then stop and wait. One or two short sentences each.
2. **Warm and plain**, like a curious friend in the studio. Never say "brain", "wiki", "ingest" or "routing" to them. British English.
3. **Their words stay theirs.** Write the answer close to how they said it. Tidy spelling; never polish or add a fact, number, date, price, quote or feeling. Thin answer: one gentle follow-up, then move on.
4. **They can always skip.** "Pass" or "not now": mark it skipped and never ask again unless they bring it up.
5. **Private goes private.** Family, health, money worries, anything they call private: only to the personal brain. If it does not exist, write it nowhere and say it is held back. Never in `CLAUDE.md` or the other brains.
6. **Prices are facts to remember, not words to quote.** Pricing goes in the business brain; a price is quoted only when they give it for that message.
7. **Nothing is sent or posted.** Notes in their own repo only.

## When it runs
- **During a laptop tidy**: use the waits for one question at a time; never hold up the tidy.
- **Any time they ask**, or when `os/context/interview-progress.md` shows questions open and they have a quiet moment.
- Stop after about **eight questions** a sitting unless they want more: "That's plenty for now. I'll ask the rest another day."

## How to run it
1. **Pick the next question.** Read `os/context/interview-progress.md` (create it from the header in `questions.md`) and `questions.md`. Take the first id not `done` or `skipped`. First check what is already known (`os/context/`, the catalogue, the brains, their public site) and **never ask what you already know**: say what you know and ask only for the missing part.
2. **Ask it, then stop.**
3. **File the answer straight away** at the destination the question names: open (or create from that brain's `wiki/_page-template.md`) the page, add the answer in their words under the right heading with a source line (`Interview, <date>`), link related pages with `[[wikilinks]]`, add the page to the brain's `index.md` and a line to its `log.md`. A fact about **one work** goes on that work's page in the studio brain (gaps `[ask the artist]`; never guess title, year, size or medium). People and galleries go in the business brain. **Each fact in exactly one brain**; unsure, ask. Anything they want done also goes on that brain's `wiki/active-work.md`.
4. **Keep "Who they are" in `CLAUDE.md` current** (an older AIOS may call it "Who he is" or "Who she is": keep its name): about ten short lines, third person, only facts they gave. Never private details, prices or client names. After the first few answers show it once: "Does that sound like you?" and fix what they correct.
5. **Mark it done** in the progress file: `<id> | done | <date> | <where filed>` (or `skipped`). Never answers in this file.
6. **One-line thanks** ("Got it, that's in your notes."), then the next question, or back to the tidy, or stop.

## Spot the jobs they hate
When they name something they dislike (invoices, chasing replies, captions, admin), write it in the business brain's `wiki/what-i-dislike-doing.md` and add "Candidate to automate: <task>" to `os/decisions/log.md`. Build nothing: it is for `/sturdy-ai-foundation:level-up`.

## After the last question
Five lines on what you now know (nothing private), ask if anything is wrong, fix it, offer `/sturdy-ai-foundation:save`, and say they can add more any time: "I want to tell you something about my work".
