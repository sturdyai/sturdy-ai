---
name: agent-build
description: Build or rebuild a voice agent for a client on the current ElevenLabs platform, from the vendor's live docs, with free validation before any paid run. Use when the owner says "build an agent for", "set up an ElevenLabs agent", "rebuild the agent", "the agent keeps failing, start again", "design the call flow", "which model should the agent use", "what can ElevenLabs do now", or for a quick pitch demo: "build a demo for this website", "demo for this prospect". NOT for running tests (→ agent-test-loop), changing a live agent (→ agent-change-control) or onboarding the end business (→ client-onboarding).
---

# Agent build

The platform changes weekly. This skill sets the order and the rules; ElevenLabs' own docs and plugin supply the mechanics. The platform map is in `references/elevenlabs-platform.md` (dated: check the changelog since that date).

**Pitch demo for a prospect?** (a website URL and a 2-3 line brief, no real tools or phone number): follow `references/prospect-demo.md` instead of the steps below. It's free and takes minutes.

0. **Toolchain check (free).**
   - The official ElevenLabs plugin is installed and signed in (`claude plugin marketplace add elevenlabs/plugin`, `claude plugin install elevenlabs@elevenlabs`, then `/mcp`). It brings the hosted MCP and ElevenLabs' Architect skills; lean on them for how each call works.
   - If you use the CLI: `elevenlabs --version` is 1.17 or later and `elevenlabs auth status` shows the right workspace. `auth whoami` and `push --no-ui` no longer exist; check `--help` before any command from memory.
   - Read the changelog since the map's date. Note anything that changes this build.
1. **Docs first, live.** Before any design, test plan or "does it support X" answer, open the vendor page for that area (`https://elevenlabs.io/docs/eleven-agents/llms.txt`; add `.md` to a page URL for clean text). Cite the page. Where your design differs from the vendor's stated pattern, follow the vendor unless the owner decides otherwise.
2. **Baseline before a rebuild.** If an agent is already live, run its existing tests first and record the number. Read its recent conversations and open Issues: they are the brief for the rebuild.
3. **Scope lock.** One page, agreed with the owner: what the agent must do on a call (usually greet, look the caller up, take details, book, hand off or take a message), what it must never do (state a price, claim a booking that did not happen, send from a test, give medical or legal advice), and what it takes a message for. Everything else is version 2.
4. **Create it, versioned.** `agents_generate` from the use case for a first draft or demo; `agents_create` once the scope page and prompt exist. Turn versioning on now (it is permanent and gives you branches, drafts and rollback). Name it `<Business> · <job>`. Set `timezone` (for example `Europe/London`) on any agent that books.
5. **Prompt.** Sections `# Personality`, `# Environment`, `# Tone`, `# Goal`, `# Guardrails`, `# Tools`, under about 2,000 tokens. Put the never-do list under `# Guardrails`. Facts the agent quotes (hours, services, addresses) go in the knowledge base, not the prompt. Add names and brands as speech keyterms and a pronunciation dictionary.
6. **Structure: free-form by default.** Use procedures before workflows. A structured procedure only where a skipped step is costly: identity, legal opt-out, payment, escalation. Write concrete, non-overlapping triggers; the agent keeps only the 5 most recently started procedures in context. A workflow only when the call genuinely branches (4 to 7 nodes, tools scoped per node, a path to `end`). One agent beats several unless a specialist needs another voice or language.
7. **Tools.** Prefer a native integration (Cal.com, Google Calendar, HubSpot…) over a hand-made webhook. Least scope per key, listed. Credentials go in workspace secrets or environment variables, never in a prompt, URL or file. Every tool has a failure path the agent says out loud (a workflow failure edge, or a `# Tools` line saying what to do when it errors). Persist decisions with a tool call or `update_state`, not inside a branch arm. Always add `end_call`, `transfer_to_number` to the human fallback, `flag_issue_for_review`, and `voicemail_detection` for outbound.
8. **Guardrails and analysis.** Turn on Focus and Manipulation. Add 2 to 4 custom guardrails, one per silent fault (no price, no false "booked"). Add success evaluation and data collection (did it book, did it save the lead), reusing analysis items where they exist.
9. **Model.** Build and debug on the cheapest capable model from `agents_list_llms`; estimate per-call cost with `agents_calculate_llm_usage` (free). The live model gets one full pass later (→ agent-test-loop).
10. **Validate free.** Stage a draft (`agents_create_draft`) or run the SDK's `validate()`: draft save validates structured procedures without publishing. Fix every error. Change one area at a time with the `agents_update_*` tools, on a branch, never `main` once anyone calls the number.
11. **Record settings.** Every setting the owner chooses (model, voice, timezone, turn taking, call limits, guardrails) goes in the settings log the same turn (→ agent-change-control).

## Verify before returning
Changelog read since the map's date; docs pages cited; scope page agreed; versioning on; draft validates; every tool has a failure path; guardrails and analysis set; settings logged. Give the owner the talk-to link (`agents_get_link`) for a free listen in the browser.

## Rules
- One fact, one brain: write only to the brain this pack owns (found in `BRAINS.md`); ask if unsure.
- Draft, never send: leave emails and messages as drafts for the owner to approve.
- Never invent a figure, date, name or quote; mark gaps `[to confirm]`.
- No paid run (tests, test calls, generations) without stating the cost first (→ agent-test-loop).
