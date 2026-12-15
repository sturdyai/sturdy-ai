# Cadence & Scheduled tasks — which skills run themselves

Two kinds of skill. **Reactive** ones fire when you act (no setup needed). **Cadence** ones should run on a schedule so they work *while your laptop is closed* — that's the 4th C. During `/onboard`, set the cadence skills up as scheduled tasks.

## Reactive — fire on demand, no scheduled task needed
`ingest` · `save` · `session-handoff` · `sync` · `connect` · `setup` · `level-up` (you describe the need → the skill fires). `update` is an on-demand manual force-sync only — the **Sturdy Ai GitHub App** auto-pushes template improvements, so you rarely need it (see the note below).

## Cadence — set these up as scheduled tasks

| Skill | Suggested schedule | Why it's autonomous |
|---|---|---|
| **`brain-compact`** (per brain) | weekly | Anti-rot — merges/tightens without you. Run from the AIOS across all its brains. |
| **`lint`** (per brain) | weekly | Surfaces broken links, orphans, contradictions for review. |
| **`audit`** | weekly or monthly | Four-Cs score — the client QBR artefact that justifies the retainer. |
| **`insights`** | weekly | Reflection → ranked actions, waiting for you when you sit down. |
| **daily brief** | daily | The flagship Cadence output — a brief in your inbox each morning. |

Set them in the AIOS so one scheduled task can sweep every brain it routes to (e.g. "compact + lint all my brains every Sunday night").

> **Logic updates are not a scheduled task.** The `sturdy-ai-foundation` plugin updates itself when its marketplace has auto-update on (`os/references/updates-and-plugin.md`).

## Who owns a scheduled task, and what it is called

Goal: each area (your personal life, each company) runs on its own, so a company can be handed to a hire or sold without untangling it.

1. **Each area owns its tasks.** A task lives in one AIOS repo, runs in that repo's cloud environment and is worked on in that repo's Claude project. It reads and writes only that repo. The Daily Brief is the one exception: it reads every area and only writes back your own ticks.
2. **Bolt on first.** A new job becomes a step in an existing task of the same area when the environment and cadence match (a weekly brain job goes in that area's Weekly AIOS check).
3. **Otherwise a new task in that area is fine**, when the area, environment or cadence differs. Ask the owner first, then add its row to the `## Scheduled tasks` register in that repo's `CLAUDE.md`.
4. **One voice.** Only the Daily Brief (if there is one) messages the owner. Every other task stays quiet and logs in its own repo (the Weekly AIOS check writes `os/maintenance-log.md`, with anything that needs the owner listed as a suggestion).
5. **Names follow `<what it does> · <area>`** in the task title, the first line of its prompt and the register: `Daily Brief · Personal`, `Weekly AIOS check · Acme`. A task named `· <repo>` by an older setup counts as the same task: rename it, never make a second.

## Names, one pattern everywhere

| Thing | Pattern | Example |
|---|---|---|
| AIOS repo | `<company>-aios` in the company's GitHub org; `<name>-personal-aios` on the person's own account | `acme-aios` |
| Claude project and cloud environment | the area's plain name, one each per repo | `Acme` |
| Scheduled task | `<what it does> · <area>` | `Weekly AIOS check · Acme` |
| Artifact | `<what it is> · <area or client>`, registered in that repo's `os/references/artifact-registry.md` | `Price list · Acme` |
| Plugin | `sturdy-ai-<pack>` | `sturdy-ai-foundation` |
| Key | `<PREFIX>_<SERVICE>_<WHAT>`, one prefix per area | `ACM_STRIPE_KEY` |

## Where scheduled tasks actually run (platform reality)

- **Claude Code app (desktop/web) → Scheduled page** (called Routines in older versions), and the **CLI `/schedule`** command — both create scheduled agents. This is the primary surface.
- **"Local scheduled tasks only run while your computer is awake."** For true 24/7 autonomy (laptop shut), use **cloud scheduled tasks** (run on Anthropic's infra) — or an external scheduler.
- **VS Code extension** is primarily interactive — it may not expose the Scheduled page. For scheduling, use the **Claude Code app / Claude Desktop / CLI `/schedule`**, not the editor extension.

> Rule of thumb: if it must run when you're not at the machine, it's a **cloud scheduled task**, not a local one.
