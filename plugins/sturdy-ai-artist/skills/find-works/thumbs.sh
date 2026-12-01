#!/bin/bash
# thumbs.sh: make small preview pictures of the best candidates so they can be looked at quickly.
#
#   thumbs.sh <candidates.tsv> [how-many] [start-at]
#
#   how-many   default 120 (best guesses first)
#   start-at   default 1; use 121 to see the next batch
#
# Writes only into a "thumbs" folder next to candidates.tsv: 420-pixel JPEG copies named 001.jpg, 002.jpg...
# plus thumbs/index.tsv (number, original path). The originals are only read, never changed or moved.
# Duplicates (rows with a duplicate_of value) and videos are skipped.

set -u
LIST="${1:?usage: thumbs.sh candidates.tsv [how-many] [start-at]}"
COUNT="${2:-120}"
START="${3:-1}"
case "$COUNT$START" in *[!0-9]*) echo "how-many and start-at must be whole numbers" >&2; exit 2 ;; esac
[ -f "$LIST" ] || { echo "Cannot find $LIST" >&2; exit 1; }
OUT="$(cd "$(dirname "$LIST")" && pwd)/thumbs"
mkdir -p "$OUT"
[ -f "$OUT/index.tsv" ] || printf 'number\tpath\tscore\n' > "$OUT/index.tsv"

# Picture rows only, no duplicates, in the order the scan ranked them.
tail -n +2 "$LIST" | awk -F'\t' '$3=="image" && $13==""' > "$OUT/.rows.tmp"
total=$(wc -l < "$OUT/.rows.tmp" | tr -d ' ')
n=0; made=0
while IFS=$'\t' read -r score path rest; do
  n=$((n+1))
  [ "$n" -lt "$START" ] && continue
  [ "$made" -ge "$COUNT" ] && break
  num=$(printf '%03d' "$n")
  if sips -Z 420 -s format jpeg "$path" --out "$OUT/$num.jpg" >/dev/null 2>&1; then
    printf '%s\t%s\t%s\n' "$num" "$path" "$score" >> "$OUT/index.tsv"
    made=$((made+1))
  else
    echo "  could not preview: $path" >&2
  fi
done < "$OUT/.rows.tmp"
rm -f "$OUT/.rows.tmp"
echo "Made $made previews in $OUT (pictures $START to $((START+made-1)) of $total). Index: $OUT/index.tsv"
