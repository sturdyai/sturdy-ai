# Sturdy Ai · Voice agency

`sturdy-ai-voice-agency` plugin. The Voice agency specialism for a Sturdy Ai AIOS: for people who build and run voice agents for small businesses (a salon, a garage, a clinic) and bill for it. It builds on the Business area (installed with it, and the Foundation). It carries the lessons of a real build that burned credits before it got reliable: follow the vendor's docs, test in a fixed loop with a spend guard, go live only after a real call, and change one thing at a time.

Written against ElevenLabs agents, because that is where the lessons come from. The habits carry to other voice platforms; the vendor-specific steps do not.

| Skill | What it does |
|---|---|
| `agent-build` | Build or rebuild a voice agent from the vendor's live docs, with free validation before any paid run |
| `agent-test-loop` | Run the paid test loop with a spend guard, judging silent faults and catchable faults differently |
| `agent-go-live` | Walk the go-live checklist, ending with one unmocked live call |
| `client-onboarding` | Onboard an end business (for example a salon): scope, access, tools, consent and handover |
| `agent-change-control` | Change a live agent safely: one test branch plus live, a freeze during tests, a settings log |

## Install

```bash
claude plugin install sturdy-ai-voice-agency@sturdyai --scope project
```

Updates arrive with the other Sturdy Ai plugins (same `sturdyai` marketplace).
