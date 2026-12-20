# Sturdy Ai · Chalet host

> **In plain words:** For seasonal chalet hosts. It writes weekly handover notes, plans menus and shopping lists, keeps an allergy sheet on your own computer only, and turns your season's wins into a CV and job-search pack at the end.

**Tier:** Work add-on · **ID:** `sturdy-ai-chalet-host` · **Version:** 0.1.2

## What it does

| Skill | What it does |
|---|---|
| `allergy-sheet` | Keep a one-page dietary and allergy sheet for the current guests, kept only on the host's machine. |
| `chalet-menu-plan` | Plan a week of chalet meals and a matching shopping list for a given group size and dietary needs. |
| `guest-handover-notes` | Write a short handover note between hosts or for the next week's arrivals: who is coming, what worked, what needs fixing and what is in stock. |
| `season-cv-pack` | Turn the season's wins log into a CV, cover note and job-search plan at the end of the season. |

## Needs

- **Required (installs with it):** [Sturdy Ai · Foundation](../sturdy-ai-foundation) (`sturdy-ai-foundation`), [Sturdy Ai · Work](../sturdy-ai-work) (`sturdy-ai-work`)
- **Usually installed together:** Sturdy Ai · Work, whose wins log feeds the CV pack.
- **Stack:** the [standard stack](../sturdy-ai-foundation/skills/setup/templates/aios/os/references/recommended-stack.md)'s Personal and Work layers. Work tools belong to the employer: never sign up to them on a personal account.

## Install

```bash
claude plugin install sturdy-ai-chalet-host@sturdyai-latest --scope project   # in development: latest channel only (sturdyai/sturdy-ai#latest)
```

The required plugins above come with it. Then say **"run setup"** if you have not already.

## More

Part of the [Sturdy Ai marketplace](../../README.md). Partners who run the client journey also install Sturdy Ai · Partner from its own private marketplace (`sturdyai/sturdy-ai-partner`, install `sturdy-ai-partner@sturdyai-partner-stable`; licensed partners only, ask team@sturdyai.uk).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
