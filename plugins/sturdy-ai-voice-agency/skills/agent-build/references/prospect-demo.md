# Prospect demo (agent-build, demo mode)

A pitch-only agent: grounded in the prospect's own website, never connected to their systems, and clearly named so it can be deleted later. Target: 2 to 5 minutes, at no paid-test cost.

## Steps
1. **Inputs (one message, ask only for what's missing):** the prospect's URL, plus a 2-3 line brief: industry, the agent's job (lead capture, support triage, after-hours capture, booking, or a mix) and tone. No brief? Assume after-hours capture plus booking, warm and professional, and say so.
2. **Scrape only what's there.** Read the homepage and the obvious pages (about, services, prices, contact, FAQs). Write a short fact sheet: name, what they do, location, hours, services and published prices, contact and booking method, 1-2 phrases in their voice. Unknown stays unknown.
3. **Draft the prompt** from `references/prompt-library.md` (in agent-build): the shared scaffold plus the template(s) for the job. Fill every `{{slot}}` from the fact sheet. Show a 5-line summary (persona, job, what it captures, tone, first message) and carry on unless the owner objects.
4. **Create the agent**, named `Demo · {Business} · {YYYY-MM-DD}`:
   - **ElevenLabs MCP (preferred, from the ElevenLabs plugin):** `agents_create` with the prompt, first message, a voice from `creative_list_voices` that fits the tone, and the cheapest capable model from `agents_list_llms`. Then `agents_get_link` for the talk-to link.
   - **CLI fallback** (`@elevenlabs/cli` 1.17 or later): `elevenlabs agents add "<name>" --from-file <config>` in the brain's `outputs/demos/agents-project/` (run `elevenlabs agents init` there first if it has no `agents.json`). Check flags with `--help`; never rely on memory.
   - **No MCP or CLI:** give the owner the prompt and first message to paste into elevenlabs.io → Agents → Create.
5. **Return the pack:** the talk-to link, the website widget snippet for a "this is on your site" moment (`<elevenlabs-convai agent-id="AGENT_ID"></elevenlabs-convai>` plus ElevenLabs' embed script from their docs), and one opening line for the pitch.
6. **Log it:** one row in the brain's `outputs/demos/demo-log.md` (`| date | business | url | agent id | job | outcome |`, create the file if missing) and one line in `log.md`.

## Verify before returning
Every fact in the prompt is on the prospect's site; the honesty rule is in the prompt; the agent is named `Demo · …`; the talk-to link opens; the demo is logged.

## Rules
- **Honesty rule in every prompt:** if the agent doesn't know, it says someone from the team will confirm and takes details. A demo that invents a price loses the sale.
- **Demo, not production.** No real tools, phone number or customer data. A booking or callback is spoken only ("I'll get that booked in for you"). When the prospect signs, the real build starts at agent-build step 0.
- **One agent per prospect,** never reused or renamed. Demos over 30 days old with no deal: offer to delete (destructive on the platform, confirm first).
- **Free by default:** no paid tests or simulated calls for a demo. Say the cost first if the owner asks for one (→ agent-test-loop).
- Never read, print or commit an API key.
