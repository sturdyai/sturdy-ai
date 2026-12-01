#!/bin/bash
# apply-moves.sh: carry out a move plan the owner has approved. MOVE ONLY. Never deletes, never overwrites.
#
#   apply-moves.sh proposed-moves.tsv             DRY RUN (default): shows every move, changes nothing
#   apply-moves.sh proposed-moves.tsv --apply     does the moves
#   apply-moves.sh --undo                         puts everything from the move log back where it came from
#
# proposed-moves.tsv has three tab-separated columns, no header (lines starting # are ignored):
#   <full path of the file>   <destination folder, inside the AIOS>   <short note, optional>
# Example:
#   /Users/you/Desktop/IMG_4521.jpg       raw/works/the-harbour     best photo
#   /Users/you/Downloads/invoice.pdf      raw/documents            looks like an invoice
#
# Where files may go (nowhere else is allowed):
#   raw/...                     the in-tray. /ingest later sorts it into the right brain, and raw/ ends empty.
#   brains/personal/raw/...     the private brain. It is uploaded to the owner's private GitHub repo, so only kinds the owner has approved go here.
# Files only: a folder is never moved.
# The only commands that change anything are mkdir and mv -n. "mv -n" refuses to overwrite: if a file with
# that name is already at the destination, the file stays put and is reported.
# Every move is written to os/tidy-log/moved.tsv (when, from, to) so it can be undone.
# That log lists private file names, so os/tidy-log/ is never uploaded either.
#
# For testing:  AIOS_ROOT=/fake/aios  TIDY_HOME=/fake/home  apply-moves.sh ...

set -u
REPO="${AIOS_ROOT:-$PWD}"   # the client's AIOS folder: run from it, or set AIOS_ROOT
[ -f "$REPO/BRAINS.md" ] || [ -d "$REPO/raw" ] || { echo "Run this from your AIOS folder (no BRAINS.md or raw/ in $REPO)" >&2; exit 1; }
# Folders never scanned or moved: the AIOS itself, our logs, plus any names in os/context/protected-folders.txt (one per line).
PROTECT=( -name "$(basename "$REPO")" -o -name tidy-log ); PROT_NAMES=()
if [ -f "$REPO/os/context/protected-folders.txt" ]; then
  while IFS= read -r n || [ -n "$n" ]; do case "$n" in ''|\#*) continue ;; esac; PROTECT+=( -o -name "$n" ); PROT_NAMES+=("$n"); done < "$REPO/os/context/protected-folders.txt"
fi
HOMEROOT="${TIDY_HOME:-$HOME}"
LOG="$REPO/os/tidy-log/moved.tsv"

MODE=dry
PLAN=""
while [ $# -gt 0 ]; do
  case "$1" in
    --apply) MODE=apply ;;
    --undo)  MODE=undo ;;
    -h|--help) sed -n '2,26p' "$0"; exit 0 ;;
    -*) echo "Unknown option: $1" >&2; exit 2 ;;
    *) PLAN="$1" ;;
  esac
  shift
done

if [ "$MODE" = undo ]; then
  [ -f "$LOG" ] || { echo "Nothing to undo: no move log at $LOG"; exit 0; }
  echo "UNDO: putting files back where they came from (nothing is overwritten)"
  # Newest first, so a file that moved twice goes back step by step.
  tail -r "$LOG" | while IFS=$'\t' read -r when from to; do
    [ -f "$to" ] || { echo "  skip (not at destination any more): $to"; continue; }
    if [ -e "$from" ]; then echo "  skip (something is already at the original place): $from"; continue; fi
    mkdir -p "$(dirname "$from")" && mv -n "$to" "$from" && echo "  back: $from"
  done
  echo "Done. The log is kept at $LOG"
  exit 0
fi

[ -n "$PLAN" ] && [ -f "$PLAN" ] || { echo "usage: apply-moves.sh proposed-moves.tsv [--apply]" >&2; exit 2; }
if [ "$MODE" = apply ]; then echo "MOVE: applying (nothing is ever deleted)"; else echo "MOVE: DRY RUN, nothing will be moved"; fi
echo "Everything goes inside: $REPO"
echo

ok=0; skipped=0; line=0
while IFS=$'\t' read -r src destdir note; do
  line=$((line+1))
  [ -z "${src:-}" ] && continue
  case "$src" in \#*) continue ;; esac
  skip() { echo "  skip line $line: $1"; skipped=$((skipped+1)); }
  # Safety checks, one by one, so a typo can never move the wrong thing.
  [ -f "$src" ] && [ ! -L "$src" ] || { skip "not a plain file: $src"; continue; }
  case "$src" in
    "$HOMEROOT"/*|/Volumes/*) : ;;
    *) skip "outside the home folder or a USB drive: $src"; continue ;;
  esac
  case "$src" in
    "$REPO"/*) skip "already inside the AIOS: $src"; continue ;;
    */Library/*|*.app/*|*.photoslibrary/*|*/.git/*|*/node_modules/*|*/.Trash/*) skip "system or app file, left alone: $src"; continue ;;
  esac
  prot=""; for n in ${PROT_NAMES[@]+"${PROT_NAMES[@]}"}; do case "$src" in */"$n"/*) prot="$n" ;; esac; done
  [ -n "$prot" ] && { skip "inside a protected folder ($prot): $src"; continue; }
  case "${destdir:-}" in
    ''|/*|*..*|*//*|*[!A-Za-z0-9\ \&\'_,.\(\)/-]*) skip "destination folder not allowed ('${destdir:-}'): use plain names like raw/works/the-harbour"; continue ;;
  esac
  case "$destdir" in
    raw|raw/*|brains/personal/raw|brains/personal/raw/*) : ;;
    *) skip "destination must be raw/... or brains/personal/raw/... (got '$destdir')"; continue ;;
  esac
  name="$(basename "$src")"
  destdir="${destdir%/}"
  dest="$REPO/$destdir/$name"
  if [ -e "$dest" ]; then skip "a file with that name is already there: $dest"; continue; fi
  if [ "$MODE" = apply ]; then
    mkdir -p "$REPO/$destdir" "$(dirname "$LOG")" || { skip "cannot create $REPO/$destdir"; continue; }
    if mv -n "$src" "$dest"; then
      printf '%s\t%s\t%s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$src" "$dest" >> "$LOG"
      echo "  moved $name  ->  $destdir/"
      ok=$((ok+1))
    else
      skip "could not move: $src"
    fi
  else
    echo "  would move $src"
    echo "         to  $destdir/$name${note:+   ($note)}"
    ok=$((ok+1))
  fi
done < "$PLAN"

echo
if [ "$MODE" = apply ]; then
  echo "Moved $ok files. Skipped $skipped. Nothing deleted. Undo any time with:  apply-moves.sh --undo"
else
  echo "$ok files would move, $skipped skipped. Run again with --apply once the owner has said yes."
fi
