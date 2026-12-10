#!/bin/bash
# classify.sh: turn the inventory into a PROPOSED move plan. Read-only: it only writes plan files.
#
#   classify.sh <inventory.tsv> <out-folder> [--skip plan.tsv] [--include-recent]
#
#   --skip plan.tsv     leave out files that are already in another plan (e.g. the artwork photos from find-works)
#   --include-recent    also plan files changed in the last 7 days (default: leave them, they may be in use)
#
# Rules are checked in this order, first match wins:
#   1. private-rules.tsv      (shipped with this skill)    bank, tax, ID, health, legal, passwords...
#   2. os/tidy-log/rules.tsv  (the owner's, optional, local)   same format; add rules as the owner teaches it their habits
#   3. kind-rules.tsv         (shipped)                    photos, video, audio, documents, design, other
#
# Writes into <out-folder>:
#   proposed-moves-rest.tsv   path, destination folder, note   -> give to apply-moves.sh after the owner says yes
#   left-in-place.tsv         path, why it was not planned (private, duplicate, recent, installer, secrets)
#
# Private files are NEVER sent to the in-tray (the in-tray can be uploaded). They go to brains/personal/raw/<topic>
# only if that private folder exists (it goes to the owner's private GitHub repo, so the skill asks the owner first); otherwise they stay exactly where they are.

set -u
export LC_ALL=C
INV="${1:?usage: classify.sh inventory.tsv out-folder [--skip plan.tsv] [--include-recent]}"
OUT="${2:?out-folder needed}"
shift 2
SKIP=""; RECENT=0
while [ $# -gt 0 ]; do
  case "$1" in
    --skip) shift; SKIP="${1:-}" ;;
    --include-recent) RECENT=1 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="${AIOS_ROOT:-$PWD}"   # the client's AIOS folder: run from it, or set AIOS_ROOT
[ -f "$REPO/BRAINS.md" ] || [ -d "$REPO/raw" ] || { echo "Run this from your AIOS folder (no BRAINS.md or raw/ in $REPO)" >&2; exit 1; }
# Folders never scanned or moved: the AIOS itself, our logs, plus any names in os/context/protected-folders.txt (one per line).
PROTECT=( -name "$(basename "$REPO")" -o -name tidy-log ); PROT_NAMES=()
if [ -f "$REPO/os/context/protected-folders.txt" ]; then
  while IFS= read -r n || [ -n "$n" ]; do case "$n" in ''|\#*) continue ;; esac; PROTECT+=( -o -name "$n" ); PROT_NAMES+=("$n"); done < "$REPO/os/context/protected-folders.txt"
fi
[ -f "$INV" ] || { echo "Cannot find $INV" >&2; exit 1; }
mkdir -p "$OUT"

RULES="$(mktemp "${TMPDIR:-/tmp}/tidyrules.XXXXXX")"; trap 'rm -f "$RULES"' EXIT
cat "$HERE/private-rules.tsv" > "$RULES"
[ -f "$REPO/os/tidy-log/rules.tsv" ] && cat "$REPO/os/tidy-log/rules.tsv" >> "$RULES"
cat "$HERE/kind-rules.tsv" >> "$RULES"
HAVE_PERSONAL=0; [ -d "$REPO/brains/personal" ] && HAVE_PERSONAL=1
SKIPFILE="${SKIP:-/dev/null}"; [ -n "$SKIP" ] && [ ! -f "$SKIP" ] && { echo "Cannot find $SKIP" >&2; exit 1; }

printf '' > "$OUT/proposed-moves-rest.tsv"
printf 'path\twhy\n' > "$OUT/left-in-place.tsv"

tail -n +2 "$INV" | awk -F'\t' -v OFS='\t' -v rules="$RULES" -v skipf="$SKIPFILE" -v recent_ok="$RECENT" -v havep="$HAVE_PERSONAL" -v home="${TIDY_HOME:-$HOME}" \
  -v moves="$OUT/proposed-moves-rest.tsv" -v left="$OUT/left-in-place.tsv" '
BEGIN{
  while ((getline l < rules) > 0) {
    if (l ~ /^#/ || l=="") continue
    n=split(l,f,"\t"); if (n<3) continue
    nr++; RF[nr]=f[1]; RX[nr]=f[2]; RD[nr]=f[3]
  }
  while ((getline s < skipf) > 0) { split(s,a,"\t"); SK[a[1]]=1 }
}
{
  path=$1; ext=$4; kind=$5; recent=$7; dup=$8
  if (path in SK) next
  if (dup!="") { print path, "duplicate of " dup " (not moved; decide later)" >> left; next }
  n=split(path,P,"/"); name=tolower(P[n]); rel=path; if (index(rel,home)==1) rel=substr(rel,length(home)+1); lpath=tolower(rel)
  dest=""; note=""
  for (i=1;i<=nr;i++) {
    v = (RF[i]=="name") ? name : (RF[i]=="path") ? lpath : (RF[i]=="ext") ? ext : (RF[i]=="kind") ? kind : ""
    if (v != "" && v ~ RX[i]) { dest=RD[i]; note=RF[i] " ~ " RX[i]; break }
  }
  if (dest=="") dest="raw/other"
  if (dest=="LEAVE") { print path, "left alone (secret, key, installer or similar)" >> left; next }
  if (dest ~ /^PRIVATE\//) {
    if (havep==1) { sub(/^PRIVATE\//,"",dest); dest="brains/personal/raw/" dest }
    else { print path, "looks private (" dest "): left where it is until the private folder exists" >> left; next }
  }
  # Recent files may be open or in use; private ones were already handled above regardless of age.
  if (recent==1 && recent_ok!=1 && dest !~ /^brains\/personal/) { print path, "changed in the last 7 days: left alone for now" >> left; next }
  print path, dest, note >> moves
}'

M=$(wc -l < "$OUT/proposed-moves-rest.tsv" | tr -d ' '); L=$(($(wc -l < "$OUT/left-in-place.tsv")-1))
echo "Proposed to move: $M files   ->  $OUT/proposed-moves-rest.tsv"
echo "Left in place:    $L files   ->  $OUT/left-in-place.tsv"
echo "By destination:"
awk -F'\t' '{c[$2]++} END{for(k in c) printf "  %6d  %s\n", c[k], k}' "$OUT/proposed-moves-rest.tsv" | sort -nr
