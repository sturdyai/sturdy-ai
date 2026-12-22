---
name: model-picker
description: Recommend which Claude model, effort level and agent setup a task needs (Haiku, Sonnet, Opus, Fable; low to max effort; solo, sub-agents or a team), live as real work starts. Use on "which model should I use", "what effort level", "Opus or Sonnet", "what should my sub-agents run on", "which model for my project", or once when a real project or build session begins. NOT for whether to build something at all.
---

# Model picker

Outcome: the owner starts real work on the right model, effort and agent scale, without burning their usage on a heavier tier than the task needs. Read `reference.md` beside this file for the tier table and escalation ladder; do not answer model names, prices or features from memory. If its "Last checked" date is over 30 days old, or this session or the `/model` picker shows a newer version than its table, say so in one clause and check Anthropic's current model docs before recommending.

## Live recommendation (default)

Fires **once**, when a real project, task or build session starts. Not on casual chat, not mid-session (an explicit ask at any time always gets a fresh answer).

**Output: one line.** Model + effort, plus agent scale and sub-agent tier when relevant. Pick it from the reference's task table:

- Start most work on Opus-tier at `medium`. Sonnet-tier for well-scoped work with a way to check it. Haiku-tier for high-volume or read-only work. Fable-tier only for the hardest, longest work, after Opus at `xhigh` falls short.
- Escalate in this order: make the work verifiable → raise effort one level → next model up at a *lower* effort. Past `high`, prefer the next model over `xhigh`, except on Opus: try `xhigh` before Fable.
- **Claude projects** (coordinator and threads): use the reference's projects table. Recommend one pair for every project; the owner changes the setting.
- **Fast Mode is off by default**; it bills extra on most plans. Say so in the same line whenever you recommend it. Check the `/model` picker for a "Requires usage credits" note before recommending Fable.
- Decide agent scale before tiers: solo by default, a few Agent calls next, a full team only on the owner's explicit say-so.

## Hard rules

- **Hold the orchestrator model for the session.** Vary sub-agent tiers and the orchestrator's effort instead. A mid-session `/model` swap re-reads the transcript uncached.
- **Pin every sub-agent.** Never leave `model` or `effort` unset on an Agent call: unpinned agents inherit the orchestrator's tier and can exhaust the usage limit. Haiku for read-only legs (search, logs, test output), Sonnet for well-scoped building, Opus where judgement or verification needs it, a verifier at or above what it checks. Keep fan-outs to 4 to 6 concurrent agents. A named agent in the plugin's `agents/` may pin its own model: don't override it without cause.
- **Pin every Mission** the same way before each `start_session` (see `/sturdy-ai-foundation:hq-and-missions`). The tool allows only the HQ's tier or cheaper.
- **Ask before stepping up.** When work falls short, say what went wrong in one line, name one step (sloppy work: effort up one level; wrong approach: the next model up) and wait for a yes. Never switch a session or a project on your own. In a project chat that misroutes work or forgets a rule, fix its instructions or memory before suggesting a bigger model. When a newer Opus or Sonnet ships, ask once whether to move every project.
- Never re-fire the live recommendation mid-session unprompted.
