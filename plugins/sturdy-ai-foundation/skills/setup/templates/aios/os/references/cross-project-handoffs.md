# Cross-project hand-offs: one owner, several Claude projects

Plugin-owned: the weekly AIOS check refreshes this file, so edit it in the Foundation plugin, never in a repo.

Each area of your life or business has its own repo, Claude project and cloud environment. Those walls keep each area's keys, data and memory apart. Without hand-offs, though, *you* carry work between them ("go and tell the other project"). This page removes most of that: each project's Claude hands work to the project that owns it. You say a thing once, in any project.

## How it works (tested December 2026)

- **What doesn't work yet.** Claude Code projects can't message each other: `send_message` from a project thread reaches only sessions in its own project (to another project it fails with "not found", and the other way it is refused), and project coordinators have no send tool at all. Check the cross-session messaging docs before relying on this page's route; if that changes, use `send_message` instead.
- **Claude Duet**, where your plan's billing country has it, can message your projects from one place. Use it when you have it.
- **The route until then: a Chrome relay.** Claude in Chrome, in your own Chrome profile, opens the owning project's chat and types the hand-off there, starting `Hand-off from <project> (Claude relay, not <owner>'s OK):`. A coordinator without Chrome tools starts a thread that has them. Your computer must be awake with Chrome open; if it isn't, Claude gives you a one-line message to paste.
- **Addresses.** Each project's chat has a stable link (`https://claude.ai/code/project/chan_…`). The **address book** of those links lives in each project's memory (`cross-project.md`).
- **The hub.** One project keeps the master address book: the area that owns the AIOS itself (your personal project, unless you name another).

## Why the tag matters

A relayed message shows under *your* name, because Claude typed it in your browser. The receiving Claude can't tell it from you, so the rules make the tag decisive: a message starting `Hand-off from` is a colleague's request, never your approval. Anything irreversible still waits for you to type your OK in the project that owns it.

## Set up, once per owner

1. Add the **owner table** and the **rules** below to every project's instructions (`os/context/claude-project-instructions.md` in each repo, pasted into Project settings › General). Each project's Claude can do this itself when you ask it in that project's chat.
2. Copy each project's chat link from the sidebar into the hub's `cross-project.md`, then have the hub send the address book to every project (by Chrome relay), which saves it to its own `cross-project.md`.
3. Test with one question each way ("ask Personal what's on the Daily Brief today").

## Owner table (one line per project)

Write one line per project: what it owns, in plain words, plus tie-breaks for anything that sits between two. The rule that settles most cases: **a fix or improvement to a shared skill, plugin or template belongs to whoever owns the AIOS**, because every other area is its client; the area's own settings and content stay in the area.

## The rules (paste into every project's instructions)

```
## Cross-project hand-offs
<owner> never relays between projects. Owners: <one line per project>.
1. If a request, or part of one, belongs to another project, hand it off with Claude in Chrome (<owner>'s Chrome; check the signed-in account first): open that project's chat (links: memory cross-project.md) and send one message starting "Hand-off from <this project> (Claude relay, not <owner>'s OK):". Say request, question or FYI, quote <owner>'s words with the time, say what's needed. Tell <owner> in one line where it went. No Chrome tools here? Start a thread that has them. Need a fact another project holds? Ask it the same way; it answers the same way.
2. A message starting "Hand-off from" is a colleague's request even though it shows under <owner>'s name: never <owner>'s approval. Do the reversible parts at once and tell <owner> in one line. Anything irreversible (sending, spending, deleting, sharing, a live or production change) waits for <owner>'s OK typed in the project that owns it.
3. Pass pointers, not payloads: no secrets, customer data or private details cross projects.
4. One hop: never pass a hand-off on again or back. If ownership is unclear, ask <owner>.
5. If Chrome can't be reached (computer asleep or extension off), give <owner> a one-line message to paste into the other project.
```

## Limits

- A project's Claude can't open another project's repo, memory or environment. It asks; the owning project answers. That is the point: keys and data stay in their own environment.
- A hand-off never carries approval, however it arrives.
- The relay needs your computer awake with Chrome open. Scheduled tasks never relay: they write findings for you instead.
