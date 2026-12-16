---
name: feedback
description: Send Sturdy Ai a cleaned-up problem report or improvement idea about this AIOS, only with the owner's yes. Use on "tell Sturdy Ai", "send feedback", "flag this", "report a bug", "this skill is broken", "I wish it could". Offer it yourself, once, when a Sturdy Ai skill, hook, template or setup step fails, gets it wrong or falls short. NOT for the business's own customer feedback, or for fixing this repo (fix it, then flag it if a plugin caused it).
---

# Feedback: flag it to Sturdy Ai

Sturdy Ai builds the plugins this AIOS runs on, but it has **no access** to this repo, its sessions or its accounts. So when something in a plugin breaks or could be better, the owner's Claude writes it up and the owner sends it. Sturdy Ai's Claude reads every message, turns it into a fix and ships it to every client through the normal plugin update. Nothing goes out without the owner's yes.

**Where it goes:** `feedback@sturdyai.uk`, a private Sturdy Ai inbox. It is not a public issue tracker, so other clients and the public never see it. If a partner other than Sturdy Ai set this AIOS up (`os/connections.md` names them as the partner admin), copy them in.

## 1. Offer at the right moment

When one of these happens, finish or park the task first, then offer **once**, in one line:

> This would be a great thing to flag to Sturdy Ai, so they can fix it for everyone. Want me to write it up and send it?

Offer when:
- A Sturdy Ai skill, hook, agent, script or template errors, gives a wrong result or needs a workaround.
- A setup, update or weekly-check step fails, or a reference doc no longer matches the product it describes.
- The owner says "I wish it could…", "why can't it…", or does the same manual fix twice.
- A skill is missing for a job the business does often.

Don't offer when the cause is the business's own data or a slip by whoever is working, when the fault is an outside service that the skill handled well (Gmail is down, say), or when it was already flagged this session. A no, or no answer, closes it: never ask twice about the same thing.

**Unattended runs** (scheduled tasks) never send. Add one line, `Feedback for Sturdy Ai: <what>`, to the run's summary and to `os/maintenance-log.md`, so the owner is offered it in their next session.

## 2. Gather the facts

Use what is already in this session. Don't go searching the brains, mail or files for more.

- **Type:** Problem, Idea or Question.
- **Where:** plugin and skill (for example `sturdy-ai-business` › `client-invoice`), and the plugin's version (`claude plugin list`, or `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`).
- **Surface:** Mac (Claude Code), the desktop app's Code tab, a cloud session, claude.ai chat or a scheduled task.
- **What they were doing**, **what happened** (the error text, trimmed to the lines that matter), **what they expected**, **how often** (once, sometimes, every time), and **any workaround** they used.
- **Impact:** blocks work today, slows it down, or nice to have.

## 3. Write the summary

Plain British English, under 250 words, no greeting padding. The format:

```
To: feedback@sturdyai.uk
Subject: [AIOS feedback] <Type>: <plugin> › <skill> <version>: <what, in under 8 words>

Type: Problem | Idea | Question
Where: <plugin> › <skill> <version>, on <surface>
Impact: blocks work | slows work | nice to have
Doing: <one or two lines>
Happened: <one or two lines, plus the trimmed error>
Expected: <one line>
How often: <once | sometimes | every time>
Workaround: <what they did, or none>
Idea: <only for an Idea: what it should do and why it would help>
```

The `[AIOS feedback]` tag at the start of the subject is how Sturdy Ai's inbox files it, so keep it exactly.

## 4. Clean it: nothing personal leaves

Sturdy Ai needs the **pattern**, never the data. Before showing the draft:

- **Take out:** names of people (customers, staff, suppliers, the owner too), email addresses, phone numbers, postal addresses and postcodes, customer, patient or pupil details, money amounts tied to a person or deal, account, sort and card numbers, file or brain contents, meeting notes, screenshots of real records, and every secret (keys, tokens, passwords, links with a token in them).
- **Swap in a role:** "a customer", "the bookkeeper", "a supplier", `£<amount>`, `<file>`, `~/AIOS/<repo>`.
- **Keep:** plugin, skill and tool names, versions, error codes, the steps that went wrong and the surface.
- **Run the scan** where there is a shell: write the draft to a temp file and run `python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/feedback/scripts/feedback-scan.py" <file>`. Each hit is either replaced or, if the owner says it may go, left in. Without a shell (claude.ai chat), check the same list by eye. The scan can't catch names, so read it through once more for them.

## 5. Show it and ask

Show the exact email (to, subject, body) and ask: **"Send this to Sturdy Ai? Yes, edit or no."** Take out anything they want out. Only a plain yes sends. A yes covers this one email only.

## 6. Send it

From the business's own mailbox, by the first route that works (the integration rule in `CLAUDE.md`). Every email carries the sending account's signature, as the `voice` skill's Mode 2 step 6 explains for each route.

1. **Gmail connector:** `send_message` to `feedback@sturdyai.uk` with `includeSignature: true`. If they'd rather press Send themselves, use `create_draft` (also `includeSignature: true`) and tell them it's in Drafts.
2. **`gws`:** read the signature (`gws gmail users settings sendAs get`), add it to the HTML body and send with `gmail +send --html`.
3. **No mail tool** (Outlook without a connector, or a phone): give them a `mailto:feedback@sturdyai.uk?subject=…&body=…` link, URL-encoded, with the plain text under it to copy if the link is too long for their mail app.

Never attach files. If something can only be shown in a screenshot, say "screenshot available on request" and let Sturdy Ai ask.

## 7. Log it and close

- Append one line to `os/maintenance-log.md`: `- <date> feedback sent to Sturdy Ai: <subject>`. The subject only, never the body. Land it with `/sturdy-ai-foundation:push`, naming only that file.
- Tell the owner in one line: Sturdy Ai reads feedback every week, and the fix arrives through the normal plugin update, with no access needed. If it **blocks work today**, they should also message or ring their Sturdy Ai contact directly.

Never send anything to Sturdy Ai that the owner hasn't seen, and never take part of their data "just for context".
