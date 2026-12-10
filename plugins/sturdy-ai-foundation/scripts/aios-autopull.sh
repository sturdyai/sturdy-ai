#!/usr/bin/env bash
# aios-autopull.sh: SessionStart hook. Keeps the AIOS checkout and every brain repo under brains/
# caught up with origin/main, WITHOUT stashing, rebasing or overwriting any file you have edited.
# All the git work lives in safe-ff.py (a plain fast-forward that refuses, naming the file, when it
# cannot be honest). This wrapper only decides when to run it and keeps a short log.
#
# Does nothing outside an AIOS (no BRAINS.md at the project root), so the plugin is harmless
# in any other folder. Never fails a session start: always exits 0.
set -uo pipefail
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
[[ "${AIOS_AUTOPULL_SKIP:-0}" == "1" ]] && exit 0

ROOT="${CLAUDE_PROJECT_DIR:-$PWD}"
[[ -f "$ROOT/BRAINS.md" ]] || exit 0
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOGDIR="${CLAUDE_PLUGIN_DATA:-${TMPDIR:-/tmp}}"; mkdir -p "$LOGDIR" 2>/dev/null
LOG="$LOGDIR/autopull.log"
log() { echo "[$(date -u +"%Y-%m-%dT%H:%M:%SZ")] $*" >>"$LOG"; }

# The AIOS repo itself, then each brain repo (brains/<name>/ with its own .git).
for repo in "$ROOT" "$ROOT"/brains/*/; do
  [[ -d "$repo/.git" ]] || continue
  out="$(python3 "$HERE/safe-ff.py" --quiet "$repo" 2>&1)"; status=$?
  log "$(basename "$repo"): $(head -n 1 <<<"$out")"
  [[ $status -ne 0 ]] && tail -n +2 <<<"$out" | sed 's/^/    /' >>"$LOG"
done
[[ -f "$LOG" ]] && tail -n 300 "$LOG" >"$LOG.tmp" 2>/dev/null && mv "$LOG.tmp" "$LOG"
exit 0
