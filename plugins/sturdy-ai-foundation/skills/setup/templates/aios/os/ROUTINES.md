# Scheduled tasks — your AIOS working while your laptop is closed

Scheduled tasks are Claude agents that run on a timetable. Three ship with every Sturdy AIOS. The **Weekly AIOS check** (§3) is set up during setup itself; the **Daily Brief** (§1) is optional and setup offers it; the Weekly Estate Sweep (§2) you can add any time. **Activate them at the END of onboarding — *after* you've wired your connections** (mail, calendar, etc.), because they depend on those.

> **Use CLOUD scheduled tasks** so they run on Anthropic's infrastructure with your laptop closed — create them with **`/schedule`** in the Claude Code CLI, or in the desktop app: **Scheduled → New task → Cloud**. Cloud scheduled tasks clone your repos from GitHub and use your wired connectors. *(Older versions of the app call this page **Routines**. Local tasks only run while the app is open — fine for testing, not for daily value.)*
>
> Heads-up: cloud scheduled tasks are rate-limited (~5 runs/day on Pro, 15 on Max). One daily + two weekly is well within that.

---

## 1. ⭐ Daily Brief — the one that shows the magic (optional)

**Schedule:** every weekday, 07:00 your time. One task only, in your personal repo if you have one (attach your company repos to it too), otherwise in your main company repo.

**What it does:** reads your important email from the last 24 hours and today's calendar, adds 3–5 news items for your industry, and writes a short brief: what needs you today, what's new, what to ignore. Optional: a spoken version (about 3 minutes) you can play with your coffee. It only reads and drafts: it never sends, replies or books anything.

**Set it up, step by step (about 10 minutes):**
1. **Connect mail and calendar on claude.ai** (Customize → Connectors): turn on Gmail and Google Calendar (or Outlook) with your own login. Scheduled tasks use these, not anything on your laptop.
2. **Pick your news.** Write 3–5 topics into the prompt below where it says `<topics>` (your industry, your customers' industry, your tools).
3. **Voice (optional).** Turn on the ElevenLabs connector on claude.ai with your own account. No account? Skip this; the text brief works on its own.
4. **Create the task:** in the Claude desktop app, Scheduled → New task → **Cloud** (or `/schedule` in Claude Code). Name it `Daily Brief`, weekdays 07:00, attach the repo above, pick that repo's environment, paste the prompt. If a `Daily Brief` task already exists, edit that one instead of making a second.
5. **Run now** once and read it. Tell Claude what to cut or add, and it updates the prompt.

**Scheduled task prompt:**
> "Produce my Daily Brief. Read only: never send, reply, accept or book anything. 1) From my mail connector, the important unread email of the last 24 hours (skip newsletters and receipts). 2) From my calendar connector, today's events, with anything to prepare. 3) 3–5 news items on <topics>, one line each with the link. 4) Check each brain's wiki/active-work.md in the attached repos for anything due today or overdue. 5) Write the brief in British English, under 300 words: Needs you today, New, Can wait. 6) If the ElevenLabs connector is on, turn the brief into speech (one take) and put the audio link at the top. Finish with the brief as your answer."

---

## 2. Weekly Estate Sweep — keeps the brain(s) clean

**Schedule:** weekly, Sunday 21:00.

**What it does:** for every brain this AIOS routes to (see `CLAUDE.md` / `BRAINS.md`): `/brain-compact` + `/lint`; then `/audit` (Four-Cs score) + `/insights`. Commits and pushes per brain. Never commits secrets.

> Logic updates are not part of this sweep: the `sturdy-ai-foundation` plugin updates itself (see `os/references/updates-and-plugin.md`).

**Scheduled task prompt (paste into `/schedule`):**
> "Run the weekly estate sweep. For each brain in BRAINS.md, run /brain-compact then /lint. Then /audit and /insights from this AIOS. Commit and push wiki/index/log changes per brain; before each push grep for secrets (.env/.pem/.key/-sa.json) and abort that push if any match. Leave the Four-Cs score and top ranked actions ready for me."

---

## 3. Weekly AIOS check — maintenance, keeps the system on the current standard

**Schedule:** weekly, Monday 07:00. Exactly one per AIOS repo, named `Weekly AIOS check · <area>` (the company's name, or `Personal`), in that repo's cloud environment. If it already exists (an older setup named it `· <repo>`: rename it), don't make another. Who owns a task and how it is named: `os/references/cadence-and-routines.md`.

**What it does:** plugin updates already happen by themselves, so this is maintenance: it confirms auto-update is still on, runs the setup checks and `/sturdy-ai-foundation:audit` against the plugin's current standard, fixes structural drift itself (settings, missing standard files, plugin-owned reference docs) and logs every change in `os/maintenance-log.md`. It never edits your brains or `CLAUDE.md`: changes there are listed as suggestions for you. Sturdy Ai never needs access to your repos for this.

**Scheduled task prompt (paste into `/schedule`):**
> "Run the weekly AIOS check from the sturdy-ai-foundation update skill (§ Weekly AIOS check) on this repo. Fix structural drift only, never brains or CLAUDE.md, push only the files you changed, and append one dated entry to os/maintenance-log.md saying what you checked, fixed and suggest."

---

## Activate at onboarding (after connections)

`/sturdy-ai-foundation:setup` creates the Weekly AIOS check with you and offers the Daily Brief. Or do it yourself:
- **CLI:** `/schedule` → paste the prompt → set the cadence → choose **cloud**.
- **App:** Scheduled → New task → **Cloud** → paste prompt + schedule.

**Want the Daily Brief later?** Ask Claude "set up my daily brief" and it walks you through §1. It's the fastest "wow", and it proves the system works while you sleep.
