#!/bin/bash
# inventory.sh: READ-ONLY list of every file in the owner's home folders, so a tidy can be planned.
#
#   inventory.sh                      scan Desktop, Downloads, Documents, Pictures, Movies, Music, iCloud Drive
#   inventory.sh --root DIR           scan DIR instead (repeat for several; also for a USB drive or testing)
#   inventory.sh --out DIR            where the report goes (default: os/tidy-log/<date>/ in the AIOS)
#
# It NEVER moves, renames, opens, edits or deletes anything. It only reads file names, sizes and dates.
# It does not read what is INSIDE a file. Output in the out folder:
#   inventory.tsv   path, bytes, modified, ext, kind, top folder, recent(1 = changed in the last 7 days), duplicate_of
#   summary.txt     counts by kind and folder, the biggest files, duplicates, files that are online-only in iCloud
#
# Left out on purpose: the AIOS and protected folders, app bundles, the Photos library, system "Library" folders,
# the Bin, node_modules, .git folders, hidden files. Photos inside the Photos app need exporting first.

set -u
export LC_ALL=C

OUT=""; ROOTS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --root) shift; ROOTS+=("${1:?--root needs a folder}") ;;
    --out)  shift; OUT="${1:?--out needs a folder}" ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done
REPO="${AIOS_ROOT:-$PWD}"   # the client's AIOS folder: run from it, or set AIOS_ROOT
[ -f "$REPO/BRAINS.md" ] || [ -d "$REPO/raw" ] || { echo "Run this from your AIOS folder (no BRAINS.md or raw/ in $REPO)" >&2; exit 1; }
# Folders never scanned or moved: the AIOS itself, our logs, plus any names in os/context/protected-folders.txt (one per line).
PROTECT=( -name "$(basename "$REPO")" -o -name tidy-log ); PROT_NAMES=()
if [ -f "$REPO/os/context/protected-folders.txt" ]; then
  while IFS= read -r n || [ -n "$n" ]; do case "$n" in ''|\#*) continue ;; esac; PROTECT+=( -o -name "$n" ); PROT_NAMES+=("$n"); done < "$REPO/os/context/protected-folders.txt"
fi
STAMP="$(date +%Y-%m-%d)"
[ -n "$OUT" ] || OUT="$REPO/os/tidy-log/$STAMP"
if [ ${#ROOTS[@]} -eq 0 ]; then
  for d in "$HOME/Desktop" "$HOME/Downloads" "$HOME/Documents" "$HOME/Pictures" "$HOME/Movies" "$HOME/Music" \
           "$HOME/Library/Mobile Documents/com~apple~CloudDocs" "$HOME/Dropbox" "$HOME/Google Drive"; do
    [ -d "$d" ] && ROOTS+=("$d")
  done
fi
mkdir -p "$OUT" || exit 1
TMP="$(mktemp -d "${TMPDIR:-/tmp}/tidyinv.XXXXXX")" || exit 1
trap 'rm -rf "$TMP"' EXIT
CUTOFF="$(date -v-7d +%Y-%m-%d)"

echo "Reading file names and sizes (read-only):"
: > "$TMP/stats.tsv"; : > "$TMP/stubs.txt"
for r in "${ROOTS[@]}"; do
  echo "  $r"
  # \( prune \) -o ... : stat prints size, tab, date, tab, path for every plain file that survives the prunes.
  find "$r" \
    \( -name node_modules -o -name .git -o -name Library -o -name .Trash -o -name Caches \
       -o -name '*.app' -o -name '*.photoslibrary' -o -name '*.imovielibrary' -o -name '*.fcpbundle' \
       -o -name '*.sparsebundle' -o -name '*.rtfd' -o -name '*.xcodeproj' \
       -o "${PROTECT[@]}" \) -prune -o \
    -type f ! -name '.*' -exec stat -f '%z%t%Sm%t%N' -t %Y-%m-%d {} + 2>/dev/null >> "$TMP/stats.tsv"
  find "$r" -type f -name '.*.icloud' -print 2>/dev/null >> "$TMP/stubs.txt"
done
TOTAL=$(wc -l < "$TMP/stats.tsv" | tr -d ' ')
echo "Found $TOTAL files."

# Add extension, kind, top folder, recent flag.
awk -F'\t' -v OFS='\t' -v cutoff="$CUTOFF" -v home="$HOME" '
function lc(s){ return tolower(s) }
{
  size=$1; mod=$2; path=$3
  n=split(path,P,"/"); name=P[n]
  ext=""; if (name ~ /\./) { m=split(name,E,"."); ext=lc(E[m]) }
  kind="other"
  if (ext ~ /^(jpg|jpeg|png|heic|heif|gif|tif|tiff|webp|bmp|dng|cr2|cr3|nef|arw|raf|orf|rw2|raw)$/) kind="image"
  else if (ext ~ /^(mov|mp4|m4v|avi|mkv|mpg|mpeg)$/) kind="video"
  else if (ext ~ /^(mp3|m4a|wav|aif|aiff|caf|flac|aac)$/) kind="audio"
  else if (ext ~ /^(pdf|doc|docx|pages|txt|rtf|md|key|numbers|xls|xlsx|csv|ppt|pptx|odt|ods)$/) kind="document"
  else if (ext ~ /^(psd|ai|indd|sketch|fig|procreate|svg|eps)$/) kind="design"
  else if (ext ~ /^(zip|rar|7z|tar|gz|dmg|pkg)$/) kind="archive"
  p=path; if (index(p,home)==1) p="~" substr(p,length(home)+1)
  k=split(p,Q,"/"); top=Q[1]; if (k>2) top=Q[1] "/" Q[2]; if (k>3 && Q[2]=="Library") top=Q[1] "/" Q[2] "/" Q[3]
  recent = (mod >= cutoff) ? 1 : 0
  print path, size, mod, ext, kind, top, recent
}' "$TMP/stats.tsv" > "$TMP/base.tsv"

# Duplicates: hash only files that share an exact size (and are at least 10 KB), at most 3000 of them.
awk -F'\t' '$2>=10240{print $2}' "$TMP/base.tsv" | sort | uniq -d > "$TMP/dupsizes.txt"
: > "$TMP/hashes.tsv"
awk -F'\t' 'FILENAME==ARGV[1]{d[$1]=1;next} ($2 in d){print $2"\t"$1}' "$TMP/dupsizes.txt" "$TMP/base.tsv" | head -3000 | \
while IFS=$'\t' read -r sz path; do
  printf '%s\t%s\n' "$(shasum -a 1 "$path" 2>/dev/null | awk '{print $1}')" "$path" >> "$TMP/hashes.tsv"
done
printf 'path\tbytes\tmodified\text\tkind\ttop\trecent\tduplicate_of\n' > "$OUT/inventory.tsv"
awk -F'\t' -v OFS='\t' 'FILENAME==ARGV[1]{H[$2]=$1; if(!($1 in first)) first[$1]=$2; next} { d=""; if ($1 in H) { f=first[H[$1]]; if (f!=$1) d=f } print $0, d }' \
  "$TMP/hashes.tsv" "$TMP/base.tsv" | sort -t$'\t' -k6,6 -k1,1 >> "$OUT/inventory.tsv"

{
  echo "Laptop inventory, $STAMP. Read-only: nothing was moved or changed. File names and sizes only; no file was opened."
  echo
  echo "Folders scanned:"; for r in "${ROOTS[@]}"; do echo "  $r"; done
  echo
  echo "Files found: $TOTAL"
  echo
  echo "By kind (count, total size):"
  tail -n +2 "$OUT/inventory.tsv" | awk -F'\t' '{c[$5]++; s[$5]+=$2} END{for(k in c) printf "  %-9s %6d files  %8.1f MB\n", k, c[k], s[k]/1000000}' | sort
  echo
  echo "By folder (the 15 fullest):"
  tail -n +2 "$OUT/inventory.tsv" | awk -F'\t' '{c[$6]++} END{for(k in c) printf "  %6d  %s\n", c[k], k}' | sort -nr | head -15
  echo
  echo "Changed in the last 7 days (left alone by default, they may be in use): $(tail -n +2 "$OUT/inventory.tsv" | awk -F'\t' '$7==1' | wc -l | tr -d ' ')"
  echo "Duplicates (same content as another file): $(tail -n +2 "$OUT/inventory.tsv" | awk -F'\t' '$8!=""' | wc -l | tr -d ' ')"
  echo "iCloud files not downloaded to this Mac (cannot be read yet): $(wc -l < "$TMP/stubs.txt" | tr -d ' ')"
  echo
  echo "Ten biggest files:"
  tail -n +2 "$OUT/inventory.tsv" | sort -t$'\t' -k2,2nr | head -10 | awk -F'\t' -v home="$HOME" '{p=$1; if(index(p,home)==1)p="~" substr(p,length(home)+1); printf "  %8.1f MB  %s\n", $2/1000000, p}'
  echo
  echo "Photos library: this scan cannot read inside the Photos app. Export photos first (Photos, select, File, Export,"
  echo "Export Unmodified Original) into the AIOS in-tray folder:  $REPO/raw/photos-export"
} > "$OUT/summary.txt"

echo
cat "$OUT/summary.txt"
echo
echo "Report saved in: $OUT   (this folder lists private file names and is never uploaded)"
