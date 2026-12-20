# Sturdy Ai · Voice agency

`sturdy-ai-voice-agency` plugin. The Voice agency specialism for a Sturdy Ai AIOS: for people who build and run voice agents for small businesses (a salon, a garage, a clinic) and bill for it. It builds on the Business area (installed with it, and the Foundation). It carries the lessons of a real build that burned credits before it got reliable: follow the vendor's docs, test in a fixed loop with a spend guard, go live only after a real call, and change one thing at a time.

> **Client work needs a partner agreement.** Practising on your own business is free. Building or running agents for paying clients with this plugin is partner work under the licence: email team@sturdyai.uk before your first client.

Written for ElevenLabs agents (ElevenAgents), checked against the platform on 10 December 2026: hosted MCP, CLI 1.17, versioning with branches and drafts, the three test types, guardrails, procedures and the Issues queue. The habits carry to other voice platforms; the vendor-specific steps do not.

## Two plugins, two jobs

| Plugin | Job |
|---|---|
| **ElevenLabs** (`elevenlabs@elevenlabs`, by ElevenLabs) | The mechanics: the hosted MCP server and ElevenLabs' own Architect skills for each API call (branches, tests, tools, procedures, workflows). |
| **Sturdy Ai · Voice agency** (this one) | The procedure: what to build first, what counts as a pass, how to spend credits, when it is safe to go live, how to change a live agent and how to look after the client. |

Install both. Where they differ, this plugin wins on spend, testing bar and go-live; ElevenLabs wins on how an API call works.

| Skill | What it does |
|---|---|
| `agent-build` | Build or rebuild an agent from the vendor's live docs, versioned from day one, with free validation before any paid run. Carries a dated map of the whole platform (`skills/agent-build/references/elevenlabs-platform.md`). Also does quick pitch demos: a prospect's website in, a demo agent and talk-to link out, in minutes (`references/prospect-demo.md`) |
| `agent-test-loop` | Run the paid test loop with a spend guard, judging silent faults (tool-call tests, zero tolerance) and catchable faults (pass rate over repeats) differently |
| `agent-go-live` | Walk the go-live checklist (AI disclosure, guardrails, privacy, Twilio number, monitoring), ending with one unmocked live call |
| `client-onboarding` | Onboard an end business (for example a salon): scope, access, data region, consent and handover |
| `agent-change-control` | Change a live agent safely: one test branch plus main, drafts, safe tool edits, merge preview, a settings log and a rollback |

## Stack

The [standard stack](../sturdy-ai-foundation/skills/setup/templates/aios/os/references/recommended-stack.md)'s Core and Business layers (Cal.com books the calls the agent takes), plus **ElevenLabs** (agents) and **Twilio** (the phone number), each on the end business's own account.

## Install

```bash
claude plugin marketplace add elevenlabs/plugin
claude plugin install elevenlabs@elevenlabs
claude plugin install sturdy-ai-voice-agency@sturdyai-stable --scope project
```

Then run `/mcp` in Claude Code and sign in to ElevenLabs in the browser (OAuth, no API key needed for the MCP). The CLI is optional: `npm i -g @elevenlabs/cli@latest`, then `elevenlabs auth login`.

Updates arrive with the other Sturdy Ai plugins (same `sturdyai-stable` marketplace).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
