#!/bin/bash
# scan.sh: READ-ONLY scan of the owner's Mac for photos and video that could be the artist's works.
#
#   scan.sh                      scan the usual home folders
#   scan.sh --root DIR           scan DIR instead (repeat --root for several; used for testing and USB drives)
#   scan.sh --out DIR            where the report goes (default: os/tidy-log/<date>/photos in the AIOS, never uploaded)
#   scan.sh --min-mp 2           ignore pictures smaller than this many megapixels (default 2)
#
# It NEVER moves, renames, edits, opens or deletes a source file. It only reads file details (name, size,
# pixel size, camera, date) and writes a report into the --out folder. Safe to run as often as you like.
#
# Output (all in the out folder):
#   candidates.tsv   one line per picture/video, best guesses first (score column)
#   summary.txt      counts by folder, camera and "shoot" (same camera, same day), plus anything skipped
#
# Needs only what every Mac has: bash, find, mdls, sips, shasum, awk.

set -u
export LC_ALL=C

MINMP=2
OUT=""
ROOTS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --root)   shift; ROOTS+=("${1:?--root needs a folder}") ;;
    --out)    shift; OUT="${1:?--out needs a folder}" ;;
    --min-mp) shift; MINMP="${1:-2}" ;;
    -h|--help) sed -n '2,17p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done
case "$MINMP" in ''|*[!0-9]*) echo "--min-mp needs a whole number" >&2; exit 2 ;; esac

STAMP="$(date +%Y-%m-%d)"
REPO="${AIOS_ROOT:-$PWD}"   # the client's AIOS folder: run from it, or set AIOS_ROOT
[ -f "$REPO/BRAINS.md" ] || [ -d "$REPO/raw" ] || { echo "Run this from your AIOS folder (no BRAINS.md or raw/ in $REPO)" >&2; exit 1; }
# Folders never scanned or moved: the AIOS itself, our logs, plus any names in os/context/protected-folders.txt (one per line).
PROTECT=( -name "$(basename "$REPO")" -o -name tidy-log ); PROT_NAMES=()
if [ -f "$REPO/os/context/protected-folders.txt" ]; then
  while IFS= read -r n || [ -n "$n" ]; do case "$n" in ''|\#*) continue ;; esac; PROTECT+=( -o -name "$n" ); PROT_NAMES+=("$n"); done < "$REPO/os/context/protected-folders.txt"
fi
[ -n "$OUT" ] || OUT="$REPO/os/tidy-log/$STAMP/photos"
if [ ${#ROOTS[@]} -eq 0 ]; then
  for d in "$HOME/Desktop" "$HOME/Downloads" "$HOME/Documents" "$HOME/Pictures" "$HOME/Movies" \
           "$HOME/Library/Mobile Documents/com~apple~CloudDocs" "$HOME/Dropbox" "$HOME/Google Drive"; do
    [ -d "$d" ] && ROOTS+=("$d")
  done
fi
mkdir -p "$OUT" || { echo "Cannot create $OUT" >&2; exit 1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/findworks.XXXXXX")" || exit 1
trap 'rm -rf "$TMP"' EXIT

# Known titles from the catalogue, so a file called "the-harbour-final.jpg" scores higher.
CAT="${WORKS_CATALOGUE:-$REPO/os/context/works-catalogue.md}"   # set from os/context/artist.md (catalogue:)
: > "$TMP/titles.txt"
if [ -f "$CAT" ]; then
  grep -E '^## ' "$CAT" | sed 's/^## *//' | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/ /g; s/  */ /g; s/^ //; s/ $//' > "$TMP/titles.txt"
fi

echo "Scanning (read-only):"
for r in "${ROOTS[@]}"; do echo "  $r"; done

# 1. Find files. Skip the AIOS and site folders, the Photos library (it cannot be read this way),
#    app bundles, caches, node_modules, git folders, and our own output.
IMG_EXT='jpg|jpeg|tif|tiff|heic|heif|png|dng|cr2|cr3|nef|arw|raf|orf|rw2|psd'
VID_EXT='mov|mp4|m4v'
: > "$TMP/files.txt"
for r in "${ROOTS[@]}"; do
  find "$r" \
    \( -name node_modules -o -name .git -o -name '*.photoslibrary' -o -name '*.app' -o -name '*.imovielibrary' \
       -o "${PROTECT[@]}" -o -name Caches \) -prune -o \
    -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.tif' -o -iname '*.tiff' -o -iname '*.heic' -o -iname '*.heif' \
       -o -iname '*.png' -o -iname '*.dng' -o -iname '*.cr2' -o -iname '*.cr3' -o -iname '*.nef' -o -iname '*.arw' \
       -o -iname '*.raf' -o -iname '*.orf' -o -iname '*.rw2' -o -iname '*.psd' \
       -o -iname '*.mov' -o -iname '*.mp4' -o -iname '*.m4v' \) \
    -print 2>/dev/null >> "$TMP/files.txt"
  # iCloud files that are online-only show up as hidden ".name.icloud" stubs. Count them: they cannot be read yet.
  find "$r" -type f -name '.*.icloud' -print 2>/dev/null >> "$TMP/icloud-stubs.txt"
done
sort -u "$TMP/files.txt" -o "$TMP/files.txt"
TOTAL=$(wc -l < "$TMP/files.txt" | tr -d ' ')
echo "Found $TOTAL pictures and videos. Reading details..."

# 2. Read the details of each file (mdls first, sips if Spotlight has not indexed it).
printf 'path\tkind\tbytes\twidth\theight\tmp\tmake\tmodel\tcreated\tcopyright\n' > "$TMP/raw.tsv"
n=0
while IFS= read -r f; do
  n=$((n+1))
  [ $((n % 200)) -eq 0 ] && echo "  ...$n of $TOTAL"
  bytes=$(stat -f %z "$f" 2>/dev/null || echo 0)
  ext=$(printf '%s' "${f##*.}" | tr '[:upper:]' '[:lower:]')
  case "$ext" in mov|mp4|m4v) kind=video ;; *) kind=image ;; esac
  md=$(mdls -name kMDItemPixelWidth -name kMDItemPixelHeight -name kMDItemAcquisitionMake \
            -name kMDItemAcquisitionModel -name kMDItemContentCreationDate -name kMDItemCopyright "$f" 2>/dev/null)
  w=$(printf '%s\n' "$md"  | awk -F' = ' '/kMDItemPixelWidth/{print $2}')
  h=$(printf '%s\n' "$md"  | awk -F' = ' '/kMDItemPixelHeight/{print $2}')
  make=$(printf '%s\n' "$md" | awk -F' = ' '/kMDItemAcquisitionMake/{gsub(/"/,"",$2);print $2}')
  model=$(printf '%s\n' "$md" | awk -F' = ' '/kMDItemAcquisitionModel/{gsub(/"/,"",$2);print $2}')
  cdate=$(printf '%s\n' "$md" | awk -F' = ' '/kMDItemContentCreationDate/{print substr($2,1,10)}')
  copy=$(printf '%s\n' "$md" | awk -F' = ' '/kMDItemCopyright/{gsub(/"/,"",$2);print $2}')
  case "$w" in ''|'(null)') w="" ;; esac
  case "$h" in ''|'(null)') h="" ;; esac
  [ "$make" = "(null)" ] && make=""; [ "$model" = "(null)" ] && model=""; [ "$copy" = "(null)" ] && copy=""
  [ "$cdate" = "(null)" ] && cdate=""
  # Spotlight has not indexed everything (USB drives, brand-new folders): ask sips, which reads the file itself.
  if [ "$kind" = image ] && { [ -z "$w" ] || [ -z "$h" ] || [ -z "$make" ]; }; then
    s=$(sips -g pixelWidth -g pixelHeight -g make -g model -g creation -g copyright "$f" 2>/dev/null)
    [ -n "$w" ] || w=$(printf '%s\n' "$s" | awk '/pixelWidth:/{print $2}')
    [ -n "$h" ] || h=$(printf '%s\n' "$s" | awk '/pixelHeight:/{print $2}')
    [ -n "$make" ]  || make=$(printf '%s\n' "$s"  | sed -n 's/^ *make: //p'  | grep -v '^<nil>$')
    [ -n "$model" ] || model=$(printf '%s\n' "$s" | sed -n 's/^ *model: //p' | grep -v '^<nil>$')
    [ -n "$copy" ]  || copy=$(printf '%s\n' "$s"  | sed -n 's/^ *copyright: //p' | grep -v '^<nil>$')
    if [ -z "$cdate" ]; then cdate=$(printf '%s\n' "$s" | sed -n 's/^ *creation: //p' | grep -v '^<nil>$' | cut -c1-10 | tr ':' '-'); fi
  fi
  [ -n "$cdate" ] || cdate=$(stat -f %Sm -t %Y-%m-%d "$f" 2>/dev/null)
  mp=0
  if [ -n "$w" ] && [ -n "$h" ]; then mp=$(awk -v w="$w" -v h="$h" 'BEGIN{printf "%.1f", w*h/1000000}'); fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$f" "$kind" "$bytes" "${w:-0}" "${h:-0}" "$mp" "$make" "$model" "$cdate" "$copy" >> "$TMP/raw.tsv"
done < "$TMP/files.txt"

# 3. Duplicates: only hash files that share an exact byte size with another file (cheap).
tail -n +2 "$TMP/raw.tsv" | awk -F'\t' '$3>0{print $3}' | sort | uniq -d > "$TMP/dupsizes.txt"
: > "$TMP/hashes.tsv"
tail -n +2 "$TMP/raw.tsv" | awk -F'\t' 'NR==FNR{d[$1]=1;next} ($3 in d){print $3"\t"$1}' "$TMP/dupsizes.txt" - 2>/dev/null | \
while IFS=$'\t' read -r sz path; do
  hsh=$(shasum -a 1 "$path" 2>/dev/null | awk '{print $1}')
  printf '%s\t%s\n' "$hsh" "$path" >> "$TMP/hashes.tsv"
done

# 4. Score. Higher = more likely to be a professional photograph of a painting.
awk -F'\t' -v OFS='\t' -v minmp="$MINMP" -v titles="$TMP/titles.txt" -v hashes="$TMP/hashes.tsv" '
function norm(s){ s=tolower(s); gsub(/[^a-z0-9]+/," ",s); gsub(/^ +| +$/,"",s); return s }
BEGIN{
  while ((getline t < titles) > 0) { if (t!="") T[++nt]=t }
  while ((getline l < hashes) > 0) { split(l,a,"\t"); H[a[2]]=a[1]; if (!(a[1] in first)) first[a[1]]=a[2] }
}
NR==1{ next }
{
  path=$1; kind=$2; bytes=$3; w=$4; h=$5; mp=$6; make=$7; model=$8; cdate=$9; copy=$10
  n=split(path,P,"/"); name=P[n]; lname=tolower(name); nname=norm(name)
  score=0; hint=""
  if (kind=="video") { print 0, path, kind, bytes, w, h, mp, make, model, cdate, copy, "", "", "video"; next }
  if (mp+0 < minmp) next                                   # thumbnails, icons, tiny pictures
  if (lname ~ /^screenshot|^screen shot/) next             # screenshots are never artworks
  if (mp>=24) score+=3; else if (mp>=12) score+=2; else if (mp>=6) score+=1
  if (bytes>=4000000) score+=1
  lm=tolower(make" "model)
  if (lm ~ /canon|nikon|sony|fuji|hasselblad|phase one|leica|olympus|panasonic|pentax|sigma|ricoh/) { score+=3; hint=hint"pro-camera;" }
  else if (lm ~ /apple|iphone|samsung|google|pixel|huawei|oneplus|xiaomi/) { hint=hint"phone;" }
  if (lname ~ /\.(tif|tiff|dng|cr2|cr3|nef|arw|raf|orf|rw2|psd)$/) { score+=1; hint=hint"tiff-or-raw;" }
  if (copy!="") { score+=2; hint=hint"copyright;" }
  if (lname ~ /-wa[0-9]+\.|whatsapp/) { score-=2; hint=hint"whatsapp;" }
  if (nname ~ /(^| )(final|hires|high res|highres|master|painting|oil|portrait|landscape|study|framed|print|edit)( |$)/) { score+=1; hint=hint"name-hint;" }
  for (i=1;i<=nt;i++) { if (index(" " nname " ", " " T[i] " ")>0 || index(nname, T[i])>0) { score+=3; hint=hint"title:" T[i] ";"; break } }
  d=""
  if (path in H) { f=first[H[path]]; if (f!=path) { d=f; hint=hint"duplicate;" } }
  key=make" "model" "cdate
  print score, path, kind, bytes, w, h, mp, make, model, cdate, copy, key, d, hint
}' "$TMP/raw.tsv" > "$TMP/scored.tsv"

# Shoot = same camera on the same day with 8 or more pictures: usually a photographer visit. Give it +1.
awk -F'\t' '$3=="image" && $14 ~ /pro-camera/ {c[$12]++} END{for(k in c) if (c[k]>=8) print k"\t"c[k]}' "$TMP/scored.tsv" > "$TMP/shoots.tsv"
awk -F'\t' -v OFS='\t' 'FILENAME==ARGV[1]{s[$1]=$2;next} { if ($3=="image" && $14 ~ /pro-camera/ && ($12 in s)) { $1=$1+1; $14=$14"shoot("s[$12]");" } print }' "$TMP/shoots.tsv" "$TMP/scored.tsv" | \
  sort -t$'\t' -k1,1nr -k7,7nr > "$TMP/sorted.tsv"

printf 'score\tpath\tkind\tbytes\twidth\theight\tmp\tmake\tmodel\tcreated\tcopyright\tshoot_key\tduplicate_of\thints\n' > "$OUT/candidates.tsv"
cat "$TMP/sorted.tsv" >> "$OUT/candidates.tsv"

# 5. Human-readable summary.
{
  echo "Photo finder scan, $STAMP. Read-only: nothing was moved or changed."
  echo
  echo "Folders scanned:"; for r in "${ROOTS[@]}"; do echo "  $r"; done
  echo
  echo "Pictures at or above ${MINMP} megapixels: $(awk -F'\t' '$3=="image"' "$TMP/sorted.tsv" | wc -l | tr -d ' ')"
  echo "Videos: $(awk -F'\t' '$3=="video"' "$TMP/sorted.tsv" | wc -l | tr -d ' ')"
  echo "Likely artwork photos (score 5 or more): $(awk -F'\t' '$3=="image" && $1>=5' "$TMP/sorted.tsv" | wc -l | tr -d ' ')"
  echo "Duplicates spotted (same bytes, same content): $(awk -F'\t' '$13!=""' "$TMP/sorted.tsv" | wc -l | tr -d ' ')"
  stubs=0; [ -f "$TMP/icloud-stubs.txt" ] && stubs=$(wc -l < "$TMP/icloud-stubs.txt" | tr -d ' ')
  echo "iCloud files not downloaded to this Mac (cannot be read yet): $stubs"
  echo
  echo "Shoots (same camera, same day, 8 or more pictures):"
  if [ -s "$TMP/shoots.tsv" ]; then sort -t$'\t' -k2,2nr "$TMP/shoots.tsv" | head -15 | awk -F'\t' '{printf "  %s pictures: %s\n",$2,$1}'; else echo "  none"; fi
  echo
  echo "Where the likely artwork photos are (score 5 or more), by folder:"
  awk -F'\t' -v home="$HOME" '$3=="image" && $1>=5 {p=$2; if (index(p,home)==1) p="~" substr(p,length(home)+1); n=split(p,P,"/"); d=P[1]; for(i=2;i<n;i++){ if(i>3)break; d=d"/"P[i]} c[d]++} END{for(k in c) printf "  %5d  %s\n", c[k], k}' "$TMP/sorted.tsv" | sort -nr | head -15
  echo
  echo "Photos library: this scan cannot read the Photos app itself. If the professional photos are in Photos,"
  echo "export them first (Photos > select > File > Export > Export Unmodified Original) into"
  echo "  $REPO/raw/photos-export"
  echo "then run the scan again."
} > "$OUT/summary.txt"

echo
cat "$OUT/summary.txt"
echo
echo "Report saved in: $OUT"
