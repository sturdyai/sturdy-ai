# Model and effort reference

Last checked: 2026-11-11, from Anthropic's model overview, effort and Claude Code model-config docs. Claude Code's default effort is `medium` on all four current models. Tiers are named by tier so the table survives version bumps: slot a new model into the same row.

## The four tiers

| Tier | Current model | Use for | Notes |
|---|---|---|---|
| **Haiku** | `claude-haiku-5-5` | Classification, tagging, routing, high-volume extraction, read-only sub-agents (search, logs, test output) | Cheapest and fastest. Not for code edits. `low` for short simple tasks. |
| **Sonnet** | `claude-sonnet-5-5` | Well-scoped work with a clear spec and a check: skill edits, brain writing, automations, everyday docs and spreadsheets | Best speed-to-intelligence mix. `high` when edge cases or verification matter. |
| **Opus** | `claude-opus-5-5` | Anything not well-scoped, complex judgement, revenue-critical client work, computer and browser work, **whenever unsure** | Claude Code's usual default. `medium` then `high`. |
| **Fable** | `claude-fable-5-2` | Major refactors, migrations, architecture, leading many sub-agents, deep research, hours-long autonomous runs | Most capable. Can bill usage credits on some plans: check `/model`. |

## Task → model → effort

| Task | Model | Effort |
|---|---|---|
| Edit a skill, write brain pages, draft a doc | Sonnet | `medium` |
| Bug in existing code, anything with edge cases | Sonnet, then Opus | `high` |
| Proposal, pricing, strategy, financial model | Opus | `medium` → `high` |
| File and tag a pile of documents | Haiku | `low` / `medium` |
| Read-only search, log or test-output reader | Haiku sub-agent | `low` |
| Big refactor, migration, many-agent build | Fable | `medium` → `high` |
| Not sure | Opus | `medium` |

## Escalation ladder (when a model fails a task)

1. Make sure it can verify its own work (a test, a build, a script).
2. Raise effort **one** level.
3. Move to the next model up, **at a lower effort** than you used on the smaller one.

Past `high`, another effort level can cost as much as a bigger model: test the bigger model at lower effort first.

## Agent scale

- **Solo** is the default. A few `Agent` calls next. A full team or workflow only when the owner opts in.
- Pin `model` and `effort` on every sub-agent. Size by independent legs, not by ambition. 4 to 6 concurrent is plenty.
- Judgement-heavy work that lacks rigour rather than raw capability: load a "slow down and verify" process skill on a cheaper model before reaching for a bigger one.

## Switches

- **Fast Mode:** off. On only for a live, latency-critical session. It bills usage credits on most plans.
- **Orchestrator:** hold one model all session. `/compact` before a deliberate switch.
- **Context:** large plans run best as one long session with sub-agent offload, not many short ones.

Sources to re-check when this is stale: https://code.claude.com/docs/en/model-config · https://docs.claude.com (Models overview, Effort).
