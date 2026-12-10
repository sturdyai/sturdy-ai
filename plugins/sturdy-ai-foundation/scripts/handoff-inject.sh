#!/usr/bin/env bash
# handoff-inject.sh: SessionStart hook (startup|clear). Prints os/handoff.md so it lands in the new
# session's context and Claude knows where you left off. Must NOT be async (async output is never
# injected). Always exits 0: a missing file never blocks a session.
ROOT="${CLAUDE_PROJECT_DIR:-$PWD}"
FILE="$ROOT/os/handoff.md"
MAX_LINES=120
[[ "${AIOS_AUTOPULL_SKIP:-0}" == "1" ]] && exit 0
[[ -f "$ROOT/BRAINS.md" && -f "$FILE" ]] || exit 0
echo "Handoff (os/handoff.md, loaded at session start; this is where the work stands):"
head -n "$MAX_LINES" "$FILE"
total=$(wc -l <"$FILE" | tr -d ' ')
(( total > MAX_LINES )) && echo "[…cut at $MAX_LINES of $total lines. Run /sturdy-ai-foundation:session-handoff to trim it]"
exit 0
