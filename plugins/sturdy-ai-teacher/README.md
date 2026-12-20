# Sturdy Ai · Teacher

> **In plain words:** For teachers using Claude on a personal account. It plans terms, units and lessons, drafts emails to parents, and keeps a report-comment bank, using labels and placeholders only. It never stores a pupil's name or record.

**Tier:** Work add-on · **ID:** `sturdy-ai-teacher` · **Version:** 0.1.2

## What it does

| Skill | What it does |
|---|---|
| `parent-email` | Draft a clear, kind email to a parent or carer: good news, a concern, a reminder or a reply. |
| `report-comments` | Build and reuse a bank of end-of-term report comment stems by subject and level, then fit them to a pupil's profile given as bullet points. |
| `term-planner` | Plan a term, unit or single lesson: objectives, sequence, activities, checks for understanding and differentiation. |

## Needs

- **Required (installs with it):** [Sturdy Ai · Foundation](../sturdy-ai-foundation) (`sturdy-ai-foundation`), [Sturdy Ai · Work](../sturdy-ai-work) (`sturdy-ai-work`)
- **Usually installed together:** Sturdy Ai · Work, whose wins log feeds your appraisal.
- **Stack:** the [standard stack](../sturdy-ai-foundation/skills/setup/templates/aios/os/references/recommended-stack.md)'s Personal and Work layers. School systems belong to the school: never copy pupil data into your own accounts.

## Install

```bash
claude plugin install sturdy-ai-teacher@sturdyai-latest --scope project   # in development: latest channel only (sturdyai/sturdy-ai#latest)
```

The required plugins above come with it. Then say **"run setup"** if you have not already.

## More

Part of the [Sturdy Ai marketplace](../../README.md). Partners who run the client journey also install Sturdy Ai · Partner from its own private marketplace (`sturdyai/sturdy-ai-partner`, install `sturdy-ai-partner@sturdyai-partner-stable`; licensed partners only, ask team@sturdyai.uk).

## Licence

**Short version:** learn from it and use it free in your own business or your own life. Don't copy it to publish or sell, don't rebrand it, and don't use it, or anything you build with it, to sell set-up, build or support work to other businesses without a partner agreement.

Licensed by STURDY AI LTD under the [PolyForm Shield License 1.0.0](LICENSE): source-available, not open source. The licence is **pending solicitor review**. Third-party notices are in [NOTICE](NOTICE). "Sturdy Ai" is a trademark of STURDY AI LTD. To use these plugins for your own clients, ask about a partner agreement: team@sturdyai.uk. Full terms in plain English: the [marketplace README](https://github.com/sturdyai/sturdy-ai#licence-in-plain-english).
