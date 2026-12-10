---
name: session-handoff
description: Use when ending a session: "wrap up", "I'm done for now", "handoff", "leave a handoff note", "where did we get to". Rewrites os/handoff.md (the short note that loads into every new session) with what is in flight and what comes next, runs save for durable decisions, and pushes. NOT for a quick one-fact capture (use save) or pulling updates (use sync).
---

# Session handoff: leave the next session a running start

`save` keeps durable facts. The handoff keeps the volatile working state so momentum survives the context window.

1. Summarise this session: what got done, decisions (also send those to `/sturdy-ai-foundation:save`), what is mid-flight.
2. **Rewrite `os/handoff.md`** (overwrite, keep it under about 60 lines). Sections: **In flight** (one block per thread: what, where it stopped, next step), **Next actions** (ranked), **Blockers and watch-outs**. Absolute dates only. It is a pointer: link durable facts to their `wiki/` page with `[[wikilinks]]` rather than repeating them. Drop finished threads.
3. Run `/sturdy-ai-foundation:save` for durable decisions.
4. Land `os/handoff.md` (and anything saved) with the `push` skill.
5. If the HQ and Missions routine is in use, follow the rename and report rules in `/sturdy-ai-foundation:hq-and-missions`.

The next session loads this file automatically (a SessionStart hook in the plugin).
