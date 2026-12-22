# Model and effort reference

Last checked: 2026-12-22, from Anthropic's models overview, choosing-a-model, effort and cost-optimisation docs, and the Claude Code model-config, changelog and Projects docs. Claude Code's default effort is `medium` on all four current models. Tiers are named by tier so the table survives version bumps: slot a new model into the same row, then check whether it moves the lines between tiers.

## The four tiers

| Tier | Current model | Use for | Notes |
|---|---|---|---|
| **Haiku** | `claude-haiku-5-5` | Classification, tagging, routing, high-volume extraction, read-only sub-agents (search, logs, test output) | Cheapest and fastest. Not for code edits. `low` for short simple tasks. |
| **Sonnet** | `claude-sonnet-5-6` | Well-scoped work with a clear spec and a check: skill edits, brain writing, automations, scheduled tasks, everyday docs and spreadsheets | Best speed-to-intelligence mix. `high` when edge cases or verification matter; `low` still beats Sonnet 5.5 and costs less. |
| **Opus** | `claude-opus-5-6` | Anything not well-scoped, complex judgement, revenue-critical client work, computer and browser work, project coordinators, **whenever unsure** | Claude Code's default on paid plans. `medium` first, then `high`. |
| **Fable** | `claude-fable-5-2` | Hours-long autonomous runs and the hardest reasoning, **only after Opus at `xhigh` falls short** | Twice Opus's price per token. Pro and standard Team seats pay usage credits for it; Max, Ultra and premium seats can spend up to half the weekly limit on it. |

**Why Fable moved to last resort (21 Dec 2026):** Opus 5.6 scores above Fable 5.2 on every benchmark in Anthropic's launch table that lists both, at half the price per token. Recheck this line when a newer Fable ships.

## Task → model → effort

| Task | Model | Effort |
|---|---|---|
| Edit a skill, write brain pages, draft a doc | Sonnet | `medium` |
| Scheduled task with a written prompt | Sonnet | `medium` |
| Bug in existing code, anything with edge cases | Sonnet, then Opus | `high` |
| Client deliverable, proposal, pricing, contract, financial model, release | Opus | `high` |
| Research, planning, strategy, design | Opus | `medium` |
| File and tag a pile of documents | Haiku | `low` / `medium` |
| Read-only search, log or test-output reader | Haiku sub-agent | `low` |
| Big refactor, migration, many-agent build | Opus | `high` → `xhigh`, then Fable `high` |
| Not sure | Opus | `medium` |

## Claude projects (coordinator and threads)

Set in **Project settings › General**. Use the same pair in every project, so behaviour and usage stay predictable.

| Role | Model | Effort | Why |
|---|---|---|---|
| **Coordinator** (the project chat) | Opus | No effort setting: the docs list a model only | It routes work and relays results; the threads do the hard thinking. |
| **Threads** | Opus | `medium` | Anthropic's recommended start. Ask for `high` in the task for client, money and release work, or anything hard to undo; ask for Sonnet when a job is well-scoped and easy to check. |

- **Fable as coordinator is overkill.** In Anthropic's own test, Fable 5.2 leading sub-agents instead of Opus 5.5 cost 19% more for about the same score, and Opus 5.6 is stronger than Opus 5.5. A coordinator that gets things wrong usually lacks context: fix the project instructions and memory first.
- **On Pro, or when limits bite:** run threads on Sonnet at `medium` and keep the coordinator on Opus.
- **After a model launch, look at the setting.** A project can stay on the older version, and a saved effort level may not carry over. Changing a project's model is the owner's call.

## Escalation ladder (when a model fails a task)

1. Make sure it can verify its own work (a test, a build, a script).
2. Raise effort **one** level.
3. Move to the next model up, **at a lower effort** than you used on the smaller one.

From Haiku or Sonnet, past `high`, try the next model up before `xhigh`: another effort level can cost as much as a bigger model. From Opus, go to `xhigh` before Fable. Effort levels are recalibrated with each model, so never carry one over from an older version: start again at `medium`.

## Agent scale

- **Solo** is the default. A few `Agent` calls next. A full team or workflow only when the owner opts in.
- Pin `model` and `effort` on every sub-agent. Size by independent legs, not by ambition. 4 to 6 concurrent is plenty.
- Judgement-heavy work that lacks rigour rather than raw capability: load a "slow down and verify" process skill on a cheaper model before reaching for a bigger one.

## Switches

- **Fast Mode:** off. On only for a live, latency-critical session. It bills usage credits on most plans.
- **Orchestrator:** hold one model all session. `/compact` before a deliberate switch.
- **Context:** large plans run best as one long session with sub-agent offload, not many short ones.

Sources to re-check when this is stale: https://platform.claude.com/docs/en/models/overview · https://platform.claude.com/docs/en/about-claude/models/choosing-a-model · https://platform.claude.com/docs/en/build-with-claude/effort · https://code.claude.com/docs/en/model-config · https://code.claude.com/docs/en/claude-projects · https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
