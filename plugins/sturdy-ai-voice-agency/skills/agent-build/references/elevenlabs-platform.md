# ElevenLabs agent platform map

The whole ElevenAgents platform on one page, so a builder knows what exists before choosing how to build. **Checked 10 Dec 2026** against the docs index, the changelog to 7 Dec 2026, CLI 1.17.1 and the hosted MCP tool list. It goes stale: before relying on a line, open the page it names (append `.md` to any docs URL for clean text) and skim the changelog since the date above.

- Docs index: `https://elevenlabs.io/docs/llms.txt` → agents section: `https://elevenlabs.io/docs/eleven-agents/llms.txt`
- Changelog: `https://elevenlabs.io/docs/changelog` (weekly; filter to ElevenAgents and Hosted MCP)

## How to reach it (pick one route per job)

| Route | Best for | Watch out |
|---|---|---|
| **Official ElevenLabs plugin** (`claude plugin marketplace add elevenlabs/plugin`, `claude plugin install elevenlabs@elevenlabs`, then `/mcp` to sign in) | Day-to-day building from Claude. Bundles the hosted MCP and ElevenLabs' own Architect skills (branches, tests, tools, procedures, workflows, triage). | Vendor skills cover the mechanics. Our skills set the order, the spend rules and the bar. Where they differ, our rules win on spend and go-live; the vendor wins on how an API call works. |
| **Hosted MCP** `https://api.elevenlabs.io/v1/mcp` (OAuth, no key; EU: `api.eu.residency.elevenlabs.io/v1/mcp`) | Conversational edits, reading conversations, tests, branches, issues. | `agents_update_*` tools **commit a new live version** on the branch you pass, `main` if none. Only `agents_create_draft` / `agents_update_draft` stage; `agents_publish_draft` commits. |
| **CLI** `@elevenlabs/cli` 1.17+ | Agents in git, CI/CD, scripting any endpoint. | Rewritten Nov to Dec 2026: no `auth whoami` (use `auth status`), no `push --no-ui`. Generated commands use underscores. Check `--help` or `--schema`. |
| **SDK** Python / JS 2.80+ (also Go, Java, C#, Ruby, PHP, Rust) | Agents, tools and workflows as code: `Agent`, `Tool`, `Workflow` builders and `agents.push()`; `validate()` runs in CI with no key. | Without an agent ID or project, `push()` creates a new agent each time. |
| **Architect** (in the dashboard) | ElevenLabs' own assistant: stages changes in a draft, opens merge proposals. Billed separately (Pro and Lite tiers). | Costs credits. Not part of our loop unless the owner chooses it. |

## Build

| Area | What it is | When we use it | Docs page |
|---|---|---|---|
| Generate / create | `agents_generate` writes prompt, first message and settings from a use case; `agents_create` takes your own prompt | Generate for a demo or first draft; create once the scope page and prompt exist | `eleven-agents/quickstart` |
| Prompt | Sections: `# Personality`, `# Environment`, `# Tone`, `# Goal`, `# Guardrails`, `# Tools`. Models weight `# Guardrails` heavily. Keep under about 2,000 tokens | Every agent | `best-practices/prompting-guide` |
| Models | Pick from `agents_list_llms`; estimate with `agents_calculate_llm_usage` (free). Backup LLM cascade on by default; `service_tier: fast` costs more | Build on the cheapest capable model, prove on the live one | `customization/llm` |
| Realtime models | Eleven Realtime v1 Mini / Max: one speech-to-speech model instead of LLM + TTS | Only when latency beats tool reliability; test tools hard | `customization/realtime-models` |
| Speech recognition | Scribe v3 Live is the default (30 Nov 2026); keyterms for names and brands | Add the business's names, streets, services as keyterms | `customization/conversation-flow` |
| Turn taking | Eagerness, timeouts, interruptions, noisy-environment message (Enterprise) | Tune after the first real calls | `customization/conversation-flow` |
| Voice | Voice, speed, expressive mode, pronunciation dictionaries, multi-voice, audio environment | Pronunciation dictionary for every awkward name | `customization/voice` |
| Language | Language presets, `language_detection` system tool | Multilingual callers only | `customization/voice/customization/language` |
| Knowledge base | Files, URLs (auto-sync), text, site crawls (with exclude patterns), RAG, the `knowledge_base` system tool | Opening hours, services, FAQs. Facts the agent quotes live here, not in the prompt | `customization/knowledge-base` |
| Procedures | Free-form (markdown guidance) or structured (typed steps, fixed order). Routed by the **trigger** text. The agent keeps the 5 most recently started in context. Visibility conditions (30 Nov 2026) hide a trigger until a dynamic variable allows it | Structured for identity checks, opt-outs, payment, escalation; free-form for the rest | `customization/procedures` |
| Workflows | Graph of subagent, tool, transfer and end nodes; LLM or expression edges; tools scoped per node with `additional_tool_ids`; Start-procedure nodes | Only when the call truly branches. Keep to 4 to 7 nodes with a path to `end` | `customization/agent-workflows` |
| Tools | Webhook (server), client (browser/app), code tools (JS run by ElevenLabs), MCP servers, integrations (Cal.com, Calendly, Google Calendar, HubSpot, Salesforce, Zendesk, Twilio API and more) | Prefer a native integration over a hand-made webhook | `customization/tools` |
| System tools | `end_call`, `transfer_to_number`, `transfer_to_agent`, `language_detection`, `skip_turn`, `voicemail_detection`, `play_keypad_touch_tone`, `update_state`, `flag_issue_for_review` | `end_call` always; `transfer_to_number` for the human fallback; `voicemail_detection` on outbound; `flag_issue_for_review` on every live agent | `customization/tools/system-tools` |
| Secrets and environments | Workspace secrets; environment variables (string, secret, auth connection) resolved per environment with `{{system__env_<label>}}`, falling back to `production` | Staging vs live endpoints without duplicating tools. Never paste a key into a prompt or tool URL | `integrate/environment-variables` |
| Personalisation | Dynamic variables, overrides, pre-call webhook (Twilio personalisation), user memory | Caller lookup before the greeting; set `timezone` (for example `Europe/London`) on booking agents | `customization/personalization` |
| Guardrails | Focus, manipulation (prompt injection), content categories, custom LLM rules (blocking or streaming; retry or end call) | Focus + manipulation on every agent, plus 2 to 4 custom rules for the silent faults | `best-practices/guardrails` |
| Analysis | Success evaluation criteria and data collection, now reusable **analysis items** shared across agents | Every live agent: did it book, did it save the lead | `customization/agent-analysis` |
| Privacy | Retention, audio saving, history redaction, per-agent Zero Retention Mode | Agree with the end business before go-live | `customization/privacy` |

## Test and ship

| Area | What it is | Docs page |
|---|---|---|
| Tests | Three types: **simulation** (multi-turn, simulated caller, up to 50 turns, up to 30 success conditions), **next reply** (`llm`: one reply scored against criteria), **tool call** (right tool, right parameters: exact, regex or LLM). Mock none, all or selected tools; fallback "call real tool" or "finish with error". `tool_mock_overrides` with `is_error` tests failure paths. Attach to the agent (`platform_settings.testing.attached_tests`), group in folders | `customization/agent-testing` |
| Repeats | `repeat_count` reruns each test and buckets failures by reason. Green 100%, amber 80% or more, red below | `customization/agent-testing` |
| Tests from calls | Turn a real conversation into a test (`agents_generate_test_from_conversation`) | `customization/agent-testing` |
| Debugger | In the agent preview: events, LLM requests, tool calls, workflow path (7 Dec 2026) | changelog |
| Versioning | Opt-in, permanent. Versions are immutable (`agtvrsn_`), branches (`agtbrch_`) like git, drafts per user per branch | `operate/versioning` |
| Merge and rebase | Preview first; conflicts take the more recent value unless forced; merge archives the source branch and moves its traffic. Rebase pulls `main` into a branch | `operate/versioning` |
| Merge proposals (alpha) | Pull-request style review: diff, test runs, recent conversations; the author cannot approve their own | `operate/merge-proposals` |
| Deployments | Traffic split across branches, must total 100%, sticky per conversation | `operate/versioning` |
| Experiments | A/B tests on live traffic | `operate/experiments` |
| Editing tools safely | Tool definitions and mocks live on the tool record, not the branch: an edit hits every agent at once. Duplicate, attach the copy on a branch, test, then swap | `customization/tools/tool-configuration/editing-tools` |

## Phone and channels

| Area | What it is | Docs page |
|---|---|---|
| Twilio native | Import a purchased number (inbound + outbound) or a verified caller ID (outbound only). Use a Twilio **API key** (SID starts `SK`) rather than the account auth token. Pin a number to a branch and environment | `phone-numbers/twilio-integration/native-integration` |
| Twilio extras | SMS conversations, personalisation webhook, regional routing, register-call (own Twilio infra), SMS one-time passcodes | `phone-numbers/twilio-integration` |
| SIP and others | SIP trunking (Telnyx, Plivo, Bandwidth, Sinch, Vonage, Exotel), Genesys, Five9, Amazon Connect, Teams | `phone-numbers/sip-trunking` |
| Outbound | Batch calling, Campaign Manager (retries, callbacks, calling windows) | `phone-numbers/batch-calls` |
| Capacity | Concurrency limits, burst pricing, call queueing | `guides/call-queueing` |
| Web and apps | Widget, React, React Native, JS, Swift v4, Kotlin, Unity, WebSocket, WebRTC | `integrate/overview` |
| WhatsApp, Slack, Telegram | Text and voice channels on the same agent; channel behaviour per channel | `whatsapp` |

## Operate

| Area | What it is | Docs page |
|---|---|---|
| Issues | Problems from live calls, test runs or reviews in one queue, raised by the agent itself via `flag_issue_for_review` | `operate/triage` |
| Conversations | Transcripts, audio, keyword and semantic search, topics | `customization/agent-analysis/smart-search` |
| Spotlight and analytics | Live insights, topic discovery, dashboards | `dashboard` |
| Alerts | Error-rate spikes to webhook, Slack or PagerDuty | `operate/alerts` |
| Post-call webhooks | Transcript and analysis pushed to your CRM when a call ends | `workflows/post-call-webhooks` |
| Routines (beta) | Multi-step automations on a schedule, a webhook or the end of a conversation | `operate/routines` |
| OpenTelemetry | Traces to your observability stack | `customization/opentelemetry-traces` |

## Legal basics (not legal advice)

- ElevenAgents terms require telling callers, before the conversation, that they are talking to AI and that the call is recorded and may be shared with ElevenLabs and its LLM providers. A verbal notice at the start of the call counts. Page: `legal/disclosure-requirement`.
- Outbound calling has its own rules (TCPA in the US; check the rules where the callee is). Page: `legal/tcpa`.
- Healthcare: HIPAA needs Zero Retention Mode and the right agreement. Page: `legal/hipaa`.
