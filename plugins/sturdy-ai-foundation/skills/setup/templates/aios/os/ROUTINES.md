# Scheduled tasks — your AIOS working while your laptop is closed

Scheduled tasks are Claude agents that run on a timetable. Three ship with every Sturdy AIOS. The **Weekly AIOS check** (§3) is set up during setup itself; the other two come once your connections are wired. **Activate them at the END of onboarding — *after* you've wired your connections** (mail, calendar, etc.), because they depend on those.

> **Use CLOUD scheduled tasks** so they run on Anthropic's infrastructure with your laptop closed — create them with **`/schedule`** in the Claude Code CLI, or in the desktop app: **Scheduled → New task → Cloud**. Cloud scheduled tasks clone your repos from GitHub and use your wired connectors. *(Older versions of the app call this page **Routines**. Local tasks only run while the app is open — fine for testing, not for daily value.)*
>
> Heads-up: cloud scheduled tasks are rate-limited (~5 runs/day on Pro, 15 on Max). One daily + two weekly is well within that.

---

## 1. ⭐ Daily Brief — the one that shows the magic

**Schedule:** every day, ~07:00 your local time.

**What it does:** pulls your important unread emails, today's calendar, and relevant news; distils them into a sharp morning brief; then generates a **voice version** (ElevenLabs) you can listen to with your coffee.

**Needs first:** mail + calendar connectors wired, a news/web source, and `ELEVENLABS_API_KEY` in `.env`.

**Scheduled task prompt (paste into `/schedule`):**
> "Produce my Daily Brief. 1) Pull my unread/important emails from the last 24h and today's calendar events via my connectors. 2) Pull 3–5 relevant news items for my industry/interests. 3) Write a sharp, British-English brief: what needs my attention today, what's new, what to ignore — prioritised, no fluff. 4) Generate a natural-voice audio version with ElevenLabs and save/deliver it. Keep it under 3 minutes spoken. Income-first framing where relevant."

---

## 2. Weekly Estate Sweep — keeps the brain(s) clean

**Schedule:** weekly, Sunday 21:00.

**What it does:** for every brain this AIOS routes to (see `CLAUDE.md` / `BRAINS.md`): `/brain-compact` + `/lint`; then `/audit` (Four-Cs score) + `/insights`. Commits and pushes per brain. Never commits secrets.

> Logic updates are not part of this sweep: the `sturdy-ai-foundation` plugin updates itself (see `os/references/updates-and-plugin.md`).

**Scheduled task prompt (paste into `/schedule`):**
> "Run the weekly estate sweep. For each brain in BRAINS.md, run /brain-compact then /lint. Then /audit and /insights from this AIOS. Commit and push wiki/index/log changes per brain; before each push grep for secrets (.env/.pem/.key/-sa.json) and abort that push if any match. Leave the Four-Cs score and top ranked actions ready for me."

---

## 3. Weekly AIOS check — keeps the system on the current standard

**Schedule:** weekly, Monday 07:00. Exactly one per AIOS repo, named `Weekly AIOS check · <repo>`, in that repo's cloud environment. If it already exists, don't make another.

**What it does:** updates the Sturdy Ai marketplace and the plugins you already have (never adds or installs anything, so nothing duplicates), runs the setup checks and `/sturdy-ai-foundation:audit` against the plugin's current standard, fixes structural drift itself (settings, missing standard files, plugin-owned reference docs) and logs every change in `os/maintenance-log.md`. It never edits your brains or `CLAUDE.md`: changes there are listed as suggestions for you. Sturdy Ai never needs access to your repos for this.

**Scheduled task prompt (paste into `/schedule`):**
> "Run the weekly AIOS check from the sturdy-ai-foundation update skill (§ Weekly AIOS check) on this repo. Fix structural drift only, never brains or CLAUDE.md, push only the files you changed, and append one dated entry to os/maintenance-log.md saying what you checked, fixed and suggest."

---

## Activate at onboarding (after connections)

`/sturdy-ai-foundation:setup` creates the Weekly AIOS check with you, and offers the other two once your connections are wired. Or do it yourself:
- **CLI:** `/schedule` → paste the prompt → set the cadence → choose **cloud**.
- **App:** Scheduled → New task → **Cloud** → paste prompt + schedule.

**Start with the Daily Brief** — it's the fastest "wow", and it proves the system works while you sleep.
