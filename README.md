<img src="plugins/sturdy-ai-foundation/assets/icon.png" alt="Sturdy Ai" width="72">

# Sturdy Ai marketplace

Claude Code plugins from [Sturdy Ai](https://sturdyai.uk), an AI and automation partner for businesses. **22 plugins, 103 skills.** You install the Foundation once, add the Areas of life you live in (business, work, personal), then one add-on for your sector, job or situation.

> **Licence, short version:** use it free in your own business or your own life. Don't sell it, rebrand it, or use it to compete with us. Source-available under PolyForm Shield 1.0.0; licence pending solicitor review. See [Licence](#licence-in-plain-english).

## How the plugins fit together

```mermaid
flowchart TB
  F["Sturdy Ai · Foundation<br/>sturdy-ai-foundation"]
  F --> B["Sturdy Ai · Business"]
  F --> W["Sturdy Ai · Work"]
  F --> P["Sturdy Ai · Personal"]
  B --> B1["Artist · Self-storage · Chauffeur<br/>Charity · Salon · Legal · Creator · Voice agency"]
  B --> PA["Partner<br/>(licensed, private code)"]
  W --> W1["Teacher · Chalet host · Sales<br/>Healthcare · Office and admin"]
  P --> P1["Job seeker · Fitness · Moving home<br/>Parent · Carer · Student"]
```

Every plugin depends on the one above it, and installing an add-on brings the layers below with it. Packs stack: you can run all three Areas at once, with one add-on on top of each.

## Install

```mermaid
flowchart LR
  A["1. Add the marketplace"] --> B["2. Install the Foundation"]
  B --> C["3. Say 'run setup'"]
  C --> D["4. Install the Areas you need"]
  D --> E["5. Install one add-on"]
  E --> F["6. Updates arrive on their own"]
```

You need Claude Code, `git` and the GitHub CLI (`gh`, logged in).

```bash
claude plugin marketplace add sturdyai/sturdy-ai
claude plugin install sturdy-ai-foundation@sturdyai
claude
```

Then say **"run setup"**: the wizard creates your repositories in your own GitHub account. Sturdy Ai gets no access to them. Add what you need, for example:

```bash
claude plugin install sturdy-ai-business@sturdyai --scope project
claude plugin install sturdy-ai-salon@sturdyai --scope project
```

## What is in it

### Foundation and Areas

| Plugin | ID | Skills | For |
|---|---|---|---|
| [Sturdy Ai · Foundation](plugins/sturdy-ai-foundation) | `sturdy-ai-foundation` | 22 | Sets up and maintains your AIOS: a Claude Code workspace of brains and skills. Install it, then say "run setup". |
| [Sturdy Ai · Business](plugins/sturdy-ai-business) | `sturdy-ai-business` | 4 | Area pack for business owners on a Sturdy Ai AIOS: client invoices, proposals, client reports and call briefs, all kept in the business brain. |
| [Sturdy Ai · Work](plugins/sturdy-ai-work) | `sturdy-ai-work` | 4 | Area pack for employees on a Sturdy Ai AIOS: a wins log, one-to-one prep and a promotion case, with a guard that keeps employer personal data out. |
| [Sturdy Ai · Personal](plugins/sturdy-ai-personal) | `sturdy-ai-personal` | 4 | Area pack for private life on a Sturdy Ai AIOS: health notes, a monthly money check, home admin and keeping in touch with people. |

### Business add-ons

| Plugin | ID | Skills | For |
|---|---|---|---|
| [Sturdy Ai · Artist](plugins/sturdy-ai-artist) | `sturdy-ai-artist` | 6 | work pages with NFC tags, a photo finder, social posts that never alter the work, collector replies and a studio interview. |
| [Sturdy Ai · Charity](plugins/sturdy-ai-charity) | `sturdy-ai-charity` | 4 | small charities and community groups: grant application drafts, funder updates, volunteer messages and trustee papers, with beneficiary data kept out. |
| [Sturdy Ai · Chauffeur](plugins/sturdy-ai-chauffeur) | `sturdy-ai-chauffeur` | 3 | chauffeur and private-hire operators: quote replies, driver job briefs and VIP preference notes on top of your booking and dispatch software. |
| [Sturdy Ai · Creator](plugins/sturdy-ai-creator) | `sturdy-ai-creator` | 4 | creators and solo media businesses: a content calendar, post batches from ideas, sponsor pitches and audience replies in your own voice. |
| [Sturdy Ai · Legal](plugins/sturdy-ai-legal) | `sturdy-ai-legal` | 3 | small law firms and legal practitioners: attendance notes, plain-English client updates and time-entry narratives, with a confidentiality guard. |
| [Sturdy Ai · Salon](plugins/sturdy-ai-salon) | `sturdy-ai-salon` | 4 | hair, beauty and wellness salons: enquiry replies, aftercare messages, rebooking nudges and review replies on top of your booking software. |
| [Sturdy Ai · Self-storage](plugins/sturdy-ai-self-storage) | `sturdy-ai-self-storage` | 3 | self-storage operators: enquiry replies, rate reviews and friendly rent nudges on top of your own storage software. |
| [Sturdy Ai · Voice agency](plugins/sturdy-ai-voice-agency) | `sturdy-ai-voice-agency` | 5 | voice-agent agencies: a docs-first build, a paid test loop with a spend guard, a go-live checklist, client onboarding and change control. |

### Work add-ons (by job type)

| Plugin | ID | Skills | For |
|---|---|---|---|
| [Sturdy Ai · Chalet host](plugins/sturdy-ai-chalet-host) | `sturdy-ai-chalet-host` | 4 | seasonal chalet hosts: guest handover notes, a weekly menu and shopping plan, a local-only allergy sheet and an end-of-season CV pack. |
| [Sturdy Ai · Healthcare](plugins/sturdy-ai-healthcare) | `sturdy-ai-healthcare` | 4 | nurses, therapists and other healthcare workers: a CPD log, anonymised reflective accounts and revalidation evidence, with a patient-data guard. |
| [Sturdy Ai · Office and admin](plugins/sturdy-ai-office) | `sturdy-ai-office` | 4 | office managers, PAs and administrators: meeting minutes, procedure write-ups, travel plans and weekly admin reports, worked in the chat and not store |
| [Sturdy Ai · Sales](plugins/sturdy-ai-sales) | `sturdy-ai-sales` | 4 | salespeople: your own quota tracker, call preparation from public information, an objection bank and win stories, with customer data kept out. |
| [Sturdy Ai · Teacher](plugins/sturdy-ai-teacher) | `sturdy-ai-teacher` | 3 | teachers: term planning, parent emails and a report-comment bank, with pupil data kept out. Wins log feeds it. |

### Personal add-ons (by life situation)

| Plugin | ID | Skills | For |
|---|---|---|---|
| [Sturdy Ai · Carer](plugins/sturdy-ai-carer) | `sturdy-ai-carer` | 4 | people caring for a family member or friend: a care log kept local, appointment preparation, a support and benefits check and respite planning. |
| [Sturdy Ai · Fitness](plugins/sturdy-ai-fitness) | `sturdy-ai-fitness` | 4 | people training for health or performance: a baseline, a progressive programme, recovery checks and weekly reviews from your own data. |
| [Sturdy Ai · Job seeker](plugins/sturdy-ai-jobseeker) | `sturdy-ai-jobseeker` | 4 | people looking for work: check a job ad against your own criteria, track applications, prepare for interviews and plan your search week. |
| [Sturdy Ai · Moving home](plugins/sturdy-ai-moving) | `sturdy-ai-moving` | 3 | people moving house: a week-by-week timeline, a change-of-address list and a room-by-room inventory. |
| [Sturdy Ai · Parent](plugins/sturdy-ai-parent) | `sturdy-ai-parent` | 4 | parents and guardians: a family week plan, school admin tracker, children's health notes kept local, and party planning. |
| [Sturdy Ai · Student](plugins/sturdy-ai-student) | `sturdy-ai-student` | 4 | students: a study planner, revision quizzes, essay structure coaching that keeps your own work yours, and a deadline tracker. |

### Partner add-on (private)

**Sturdy Ai · Partner** is for AI and automation partners who run the client journey (Identify, Develop, Adopt). It is listed in this marketplace (`sturdy-ai-partner@sturdyai`), but its code lives in the private [sturdyai/sturdy-ai-partner-marketplace](https://github.com/sturdyai/sturdy-ai-partner-marketplace), so it installs only for licensed partners with access to that repository; anyone else gets a refused download. Ask team@sturdyai.uk.

## Updates

Setup switches auto-update on for this marketplace (`"autoUpdate": true` in your AIOS `.claude/settings.json`). By hand:

```bash
claude plugin marketplace update sturdyai
claude plugin update sturdy-ai-foundation@sturdyai
```

Then restart Claude Code or run `/reload-plugins`.

## Naming rules

IDs are `sturdy-ai-<word>`; display names are "Sturdy Ai · <Word>"; an add-on's description begins with its tier ("Business add-on: …"). Examples in every skill are generic (`name@example.com`, "Example Ltd", `+44 7700 900123`). The Foundation's `pack-builder` skill checks new packs against these rules.

## Maintainers

- Two channels, Anthropic's [release-channel pattern](https://code.claude.com/docs/en/plugins/host-marketplace#run-release-channels): the root catalog (`sturdyai`) pins every plugin to the `stable` branch and is what clients add; `channels/latest/` (`sturdyai-latest`) pins the same plugins to `main` for our own testing (`claude plugin marketplace add ./channels/latest` from a clone). Never push to `stable` by hand: `plugin-release.sh promote` moves it after the test gate.
- Plugins whose code is private (Partner) are listed here with a `git-subdir` source pointing at their private repo, pinned to that repo's `stable` (root catalog) or `main` (latest). Promote moves that repo's `stable` too. Without access the install is refused cleanly (tested 10 Dec 2026).
- Renaming a plugin: never just change `name`. Add the old → new pair to the `renames` map in both catalogs (append-only), so existing installs migrate themselves ([Anthropic: rename or remove a plugin](https://code.claude.com/docs/en/plugins/host-marketplace#rename-or-remove-a-plugin)). `sturdy-ai` → `sturdy-ai-foundation` on 10 Dec 2026.
- A new pack goes into the latest catalog first, and into the root catalog in the PR that releases it (clients read the root catalog from `main`, so it must never list a pack `stable` doesn't have yet).
- Bump `version` in a plugin's `plugin.json` on every change, or installs stay on the cached copy.
- Check before pushing: `claude plugin validate .`, `claude plugin validate plugins/<id>`, and `python3 plugins/sturdy-ai-foundation/skills/pack-builder/scripts/check-packs.py .`.
- Security: see [SECURITY.md](SECURITY.md). Contributing: see [CONTRIBUTING.md](CONTRIBUTING.md). Trademarks: see [TRADEMARKS.md](TRADEMARKS.md).

## Licence, in plain English

> **Status:** licence pending solicitor review. Until it is confirmed, treat the terms below as a draft.

**Short version:** use it free in your own business or your own life. Don't sell it, rebrand it, or use it to compete with us.

These plugins are **source-available**, not open source. All the code is public so you can see exactly what it does. It is licensed by **STURDY AI LTD** under the [PolyForm Shield License 1.0.0](LICENSE).

**You can:**
- install and use every plugin for free, for your own business, your employer's internal work, or your personal life;
- change the plugins and templates to suit you;
- share unmodified copies, provided LICENSE and NOTICE go with them.

**You can't:**
- sell, resell, sublicense or white-label the plugins, changed or not;
- offer a product or service that competes with the plugins, or with what STURDY AI LTD provides using them. That covers set-up, implementation, training, support or care-plan services built on these plugins;
- use the "Sturdy Ai" name or logo for your own product (see [TRADEMARKS.md](TRADEMARKS.md)).

If you'd like to do something the licence doesn't allow, such as offering the plugins to your own clients, ask us about a partner licence: team@sturdyai.uk.

If you break the terms by mistake, the licence gives you 32 days after we tell you to put it right.

This summary is to help you. The [LICENSE](LICENSE) is what counts.

### Your content is yours

Everything you create with the plugins belongs to you: your brain, notes, documents and outputs. We claim no rights in it. Templates we supply stay under our licence, but your edits and the content you write into them are yours.

### Where your data goes

The plugins run on your own computer, in your own Claude account, and save to your own files and your own GitHub repository. **None of your data is sent to STURDY AI LTD.** The tools the plugins use (Claude, GitHub, Google and any connector you add) handle your data under their own terms and privacy policies. Our privacy policy: https://sturdyai.uk/privacy.

**The Work pack** is for your own career record only. Its `employer-data-guard` skill tries to stop your employer's personal data (customers, pupils, patients, colleagues) getting into your personal brain. It is a safety net, not a guarantee, and it does not make anything "GDPR compliant". Your employer controls that data. Follow its rules, and don't paste it in.

### AI output: check it

The plugins guide Claude, an AI model made by Anthropic. AI output can be wrong, incomplete or out of date, and it can sound confident when it isn't. **Read and check everything before you rely on it, send it or act on it.** Nothing the plugins produce is legal, tax, financial, medical or employment advice. For those, speak to a qualified professional.

### Third-party tools

The plugins work with services we don't own or control, including Anthropic's Claude and Claude Code, GitHub and Google Workspace. You need your own accounts, you accept their terms, and you pay their charges. We aren't responsible for their availability, changes, pricing or how they handle your data.

### No warranty

The plugins are free and come **as is**, without any warranty or condition. As far as the law allows, STURDY AI LTD is not liable for any loss or damage arising from them or from their use. Nothing here limits liability that the law does not allow us to limit, such as liability for death or personal injury caused by negligence, or for fraud. If you are a consumer, your statutory rights are not affected.

### Not affiliated with Anthropic

Sturdy Ai is an independent company. We are not partnered with, sponsored by or endorsed by Anthropic. "Claude" and "Claude Code" are trademarks of Anthropic PBC.

### Credits

Parts of the Foundation templates are adapted from other people's work under their own licences. See [NOTICE](NOTICE).

### Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributors sign a short CLA. Report security issues privately to team@sturdyai.uk.

© 2026 STURDY AI LTD · Company number 17338547 · Registered in England and Wales · Bean Hill Barn, Witham Friary, Frome, Somerset, BA11 5HD · ICO registration ZC312634
