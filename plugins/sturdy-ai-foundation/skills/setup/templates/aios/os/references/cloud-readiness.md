# Cloud readiness: every job runs in the cloud unless it can't

Your AIOS works in two places: on your computer, and in the cloud (Claude projects, claude.ai/code and cloud scheduled tasks, which run on a fresh Ubuntu machine with your laptop shut). A skill or script that only works on one person's Mac breaks the moment it runs anywhere else. This page is the rule that stops that. Environment detail: `os/references/cloud-environment.md`.

## The rule
- **Cloud first.** Every skill and script runs in a cloud session unless it is marked Mac only (below), with its reason.
- **No machine paths.** A script finds the repo from its own location (`ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"`); a hook uses `${CLAUDE_PROJECT_DIR}`. Never `/Users/<name>/...`, `/opt/homebrew/...` or `/Applications/...` without a fallback that works on Linux.
- **No system fonts.** A design that needs a font bundles a licence-safe copy in the skill's `assets/fonts/` and installs it at render time. A Mac font is missing in the cloud and the layout breaks silently.
- **Installs go in the setup script.** Anything a cloud job needs goes in `os/cloud-env/setup.sh` (npm, pip or apt), never `brew` alone, which is Mac only. Every install hint names both: `brew` for the Mac, `npm`/`pip`/`apt` for the cloud. Node CLIs also need the proxy wrapper the script already writes (add the command name to `NODE_CLIS`).
- **Keys are network secrets.** A cloud key lives in the environment as a network secret for that vendor's host, never in the script, a file or a variable. The CLI gets a placeholder key and the proxy swaps in the real one, so no session ever sees it.
- **Scheduled jobs are cloud scheduled tasks.** A Mac LaunchAgent or cron job only runs while that Mac is awake. Anything that must run on a timetable is a cloud scheduled task in this repo's environment, listed in `CLAUDE.md` § Scheduled tasks. Tasks belong to one person's Claude account, so the register is how a colleague finds them.
- **No Mac-only commands** (`date -j`, `sed -i ''`, `osascript`, `textutil`, `open`): use Python or a portable form. If a step truly needs the Mac (a desktop app, the Mac Contacts app), the skill says so and skips it in the cloud.
- **Files reach the person** in a cloud thread by being saved and attached to the reply, not by a Mac-only file tool.

## Mac-only by design
A skill or script that must stay on the Mac says so near its top, as one line: `Mac only: <reason>`. (This page is plugin-owned and the Weekly AIOS check refreshes it, so the reason lives with the skill, not here.) Built-in examples:
- The in-tray watcher (`os/launchd/`): it watches the local `raw/` folder, which never leaves this computer.
- Anything that drives a desktop app or a signed-in browser on this computer.

## Checking
The setup check (`verify-setup.sh`, run by the Weekly AIOS check) notes any script or skill that names a machine path, so drift shows up as a suggestion in `os/maintenance-log.md`.
