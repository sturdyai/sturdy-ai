# Sturdy Ai · Self-storage

> **In plain words:** For people who run a self-storage site. It drafts replies to enquiries in your voice, reviews your rates against occupancy and local competitors, and writes kind, firm rent reminders. It sits on top of your storage management software and does not replace it.

**Tier:** Business add-on · **ID:** `sturdy-ai-self-storage` · **Version:** 0.1.2

## What it does

| Skill | What it does |
|---|---|
| `storage-enquiry-reply` | Draft a reply to a self-storage enquiry in the owner's voice, using their current unit sizes and rates. |
| `storage-rate-review` | Review unit rates against occupancy, local competitors and the operator's own history, and write a short recommendation. |
| `storage-rent-nudge` | Draft kind, firm reminder messages for customers whose storage rent is late, from a friendly first nudge to a clear second reminder. |

**What it does not replace:** Bookings, billing, contracts, gate access and unit availability stay in your storage management software.

## Needs

- **Required (installs with it):** [Sturdy Ai · Foundation](../sturdy-ai-foundation) (`sturdy-ai-foundation`), [Sturdy Ai · Business](../sturdy-ai-business) (`sturdy-ai-business`)
- **Usually installed together:** Sturdy Ai · Business, and your storage management software.
- **Stack:** the [standard stack](../sturdy-ai-foundation/skills/setup/templates/aios/os/references/recommended-stack.md)'s Core and Business layers (Google Business Profile, on its Watchlist, is worth adding for reviews), plus the site's own storage management software. Add the voice-agent build (ElevenLabs + Twilio) if the site wants calls answered out of hours.

## Install

```bash
claude plugin install sturdy-ai-self-storage@sturdyai-latest --scope project   # in development: latest channel only (sturdyai/sturdy-ai#latest)
```

The required plugins above come with it. Then say **"run setup"** if you have not already.

## More

Part of the [Sturdy Ai marketplace](../../README.md). Partners who run the client journey also install Sturdy Ai · Partner from its own private marketplace (`sturdyai/sturdy-ai-partner`, install `sturdy-ai-partner@sturdyai-partner-stable`; licensed partners only, ask team@sturdyai.uk).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
