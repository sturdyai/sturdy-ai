#!/usr/bin/env bash
# push-paths.sh — land specific files on origin/main WITHOUT touching the working tree.
#
# Why: `git pull --rebase --autostash` on a dirty tree can leave a stash + conflict markers,
# local main falls behind, and every later push is rejected.
# This copies the named files into a throwaway worktree cut from fresh origin/main,
# commits there, pushes, and removes the worktree. your work in progress is never stashed or rebased.
# It then runs safe-ff.py (beside this script) so the live checkout catches up to what was just
# pushed; without that, local main never moves and the gap only grows.
#
# A push never undoes newer work on main. A file is copied over main's version only when the
# local copy was built on that version. If main has moved past the version it was built on:
#   - not edited here        -> left out; main's newer version stands
#   - edited here, no clash  -> both sets of edits are merged, pushed, and handed back to the
#                               local file ("MERGED <file>" on stderr)
#   - edited in the same place, or deleted on main -> "CLOUD-CONFLICT <file>", exit 1, nothing pushed
#
# Usage: push-paths.sh "<commit message>" <path> [<path>...]   (paths relative to repo root)
# Exit: 0 pushed (or nothing changed) · 1 failed — report it, never stay silent.
# stdout is the one-word verdict (PUSHED <sha> | NOTHING-TO-COMMIT); everything else is stderr.
set -euo pipefail

REPO="${AIOS_REPO:-$(git rev-parse --show-toplevel)}"
BIN="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MSG="${1:?commit message}"; shift
[ "$#" -gt 0 ] || { echo "no paths given" >&2; exit 1; }
# Paths are names, never patterns: `notes[1].md` must not also push `notes1.md`.
export GIT_LITERAL_PATHSPECS=1

cd "$REPO"
git fetch origin main -q
TMP="$(mktemp -d)"; WT="$TMP/aios-push"
trap 'git -C "$REPO" worktree remove --force "$WT" 2>/dev/null || true; rm -rf "$TMP"' EXIT
git worktree add --detach "$WT" origin/main -q
BASES="$(git rev-parse --absolute-git-dir)/aios-safe-ff/bases"
MERGED="$TMP/merged.list"; : > "$MERGED"

fail() { echo "$1" >&2; exit 1; }

# The version a local file was built on. safe-ff.py notes it when it leaves an edited file alone
# while main moves past it; otherwise it is the live HEAD's copy (which matters only while the
# checkout is behind — once level, HEAD's copy IS main's and there is nothing to reconcile).
base_of() {
  local b=""
  if [ -f "$BASES" ]; then b=$(P="$1" awk -F'\t' '$2 == ENVIRON["P"] { print $1; exit }' "$BASES"); fi
  [ -n "$b" ] || b=$(git rev-parse -q --verify "HEAD:$1" 2>/dev/null || true)
  if [ -n "$b" ] && [ "$(git cat-file -t "$b" 2>/dev/null || true)" != blob ]; then b=""; fi
  printf '%s' "$b"
}

# Main changed this file after the version the local copy was built on, and it was edited here
# too: a three-way merge, the same one `git rebase` would do. Clean -> push the merged file.
merge_in() {
  local f="$1" base="$2" theirs="$3" ours="$4" n
  n="$TMP/m$(wc -l < "$MERGED" | tr -d ' ')"
  { git cat-file blob "$base" > "$n.base" && git cat-file blob "$theirs" > "$n.theirs"; } 2>/dev/null ||
    fail "CLOUD-CONFLICT — $f changed on main and here, and their common version is unreadable; not pushed"
  cp -- "$f" "$n.ours"
  git merge-file -q "$n.ours" "$n.base" "$n.theirs" 2>/dev/null ||
    fail "CLOUD-CONFLICT — $f was edited here and on main in the same place; not pushed. Bring main's edits into your copy, then push again."
  cat "$n.ours" > "$WT/$f"
  printf '%s\t%s\n' "$ours" "$f" >> "$MERGED"
  echo "MERGED $f — main had newer edits; yours and main's are both kept" >&2
}

# Something of the wrong type sits where this file must go (a folder became a file, or the
# reverse). Left in place, cp would copy INTO it — the folder/folder nesting bug again.
clear_way() {
  local f="$1" dir
  dir="$(dirname -- "$f")"
  while [ "$dir" != "." ] && [ "$dir" != "/" ]; do
    if [ -L "$WT/$dir" ] || { [ -e "$WT/$dir" ] && [ ! -d "$WT/$dir" ]; }; then rm -f -- "$WT/$dir"; fi
    dir="$(dirname -- "$dir")"
  done
  if [ -d "$WT/$f" ] && [ ! -L "$WT/$f" ]; then rm -rf -- "$WT/$f"; else rm -f -- "$WT/$f"; fi
}

# One file, repo-relative. Paths deleted locally are skipped, not deleted on main.
land() {
  local f="$1" base theirs ours
  [ -e "$f" ] || [ -L "$f" ] || return 0
  if [ -d "$f" ] && [ ! -L "$f" ]; then return 0; fi          # a nested repo, not a file
  if [ -f "$f" ] && [ ! -L "$f" ]; then
    if [ -f "$WT/$f" ] && [ ! -L "$WT/$f" ]; then
      if cmp -s -- "$f" "$WT/$f"; then return 0; fi           # main already has exactly this
      base=$(base_of "$f")
      theirs=$(git -C "$WT" rev-parse -q --verify "HEAD:$f" 2>/dev/null || true)
      if [ -n "$base" ] && [ -n "$theirs" ] && [ "$base" != "$theirs" ]; then
        ours=$(git hash-object -- "$f")
        if [ "$ours" = "$base" ]; then return 0; fi           # not edited here: main's newer version stands
        merge_in "$f" "$base" "$theirs" "$ours"
        return 0
      fi
    elif [ ! -e "$WT/$f" ] && [ ! -L "$WT/$f" ]; then
      base=$(base_of "$f")
      if [ -n "$base" ]; then                                 # tracked here, gone from main: main deleted it
        if [ "$(git hash-object -- "$f")" = "$base" ]; then return 0; fi
        fail "CLOUD-CONFLICT — $f was deleted on main but edited here; not pushed"
      fi
    fi
  fi
  clear_way "$f"
  mkdir -p -- "$WT/$(dirname -- "$f")"
  cp -P -- "$f" "$WT/$f"
}

# Copy file by file — exactly what `git add` would stage (tracked + untracked, never ignored).
# The old `cp -R "$p" "$WT/$p"` copied a folder INTO its existing twin, so every folder push
# landed one level down (a nested duplicate folder tree on main)
# while the real files on main stayed stale.
for p in "$@"; do
  GIT_OPTIONAL_LOCKS=0 git ls-files -z --cached --others --exclude-standard -- "$p" |
  while IFS= read -r -d '' f; do land "$f"; done
done

# Deletions, opt-in (PUSH_PATHS_DELETE=1; an automated caller may set it). A file NAMED in the
# arguments that is gone here is deleted on main too — but only if main still holds the exact
# version this copy was built on. If main edited it since, that is a CLOUD-CONFLICT, never a
# silent loss. Folder arguments never delete: only an explicit file name does.
# WHY: without this, a deleted file lingers on main and is re-synced back later.
if [ "${PUSH_PATHS_DELETE:-0}" = "1" ]; then
  for p in "$@"; do
    [ -e "$p" ] || [ -L "$p" ] && continue                   # still here: handled above
    [ -f "$WT/$p" ] || [ -L "$WT/$p" ] || continue            # main has no file there either
    base=$(base_of "$p"); theirs=$(git -C "$WT" rev-parse -q --verify "HEAD:$p" 2>/dev/null || true)
    [ -n "$base" ] || continue                                # never tracked here: not ours to delete
    [ "$base" = "$theirs" ] || fail "CLOUD-CONFLICT — $p was deleted here but edited on main; not pushed"
    rm -f -- "$WT/$p"
    echo "DELETED $p" >&2
  done
fi

# A merged file is handed back, so the local copy holds what was actually pushed — but only if
# nobody has touched it since it was read.
hand_back() {
  local ours f tmp
  while IFS=$'\t' read -r ours f; do
    if [ ! -f "$REPO/$f" ] || [ -L "$REPO/$f" ]; then continue; fi
    if [ "$(git -C "$REPO" hash-object -- "$f")" != "$ours" ]; then
      echo "LEFT-ALONE $f — edited while the push ran; your copy does not have main's edits yet" >&2; continue
    fi
    tmp="$REPO/$f.aios-merge.$$"
    if cp -p -- "$REPO/$f" "$tmp" && git -C "$WT" cat-file blob "HEAD:$f" > "$tmp" 2>/dev/null; then
      mv -f -- "$tmp" "$REPO/$f"
    else
      rm -f -- "$tmp"
    fi
  done < "$MERGED"
}

# The live checkout's status line goes to stderr: stdout stays the one-word verdict callers read.
catch_up() { python3 "$BIN/safe-ff.py" --no-fetch --quiet "$REPO" >&2 || true; }

cd "$WT"
git add -- "$@"
if git diff --cached --quiet; then echo "NOTHING-TO-COMMIT"; hand_back; catch_up; exit 0; fi

# Secret tripwire on the staged diff only. Added lines only — a secret on a removed or context
# line is already on main, and blocking its clean-up helps nobody. Never echo the match: it IS
# the secret, and both streams end up in routine logs. `grep -c`, not `-q`: under pipefail an
# early exit kills the upstream grep and the whole test reads as "no match".
SECRET_RE='sk-ant-[A-Za-z0-9_-]{20}|AIza[0-9A-Za-z_-]{30}|ghp_[A-Za-z0-9]{20}|xox[baprs]-[A-Za-z0-9-]{10}|BEGIN [A-Z ]*PRIVATE KEY'
if names=$(git diff --cached --name-only | grep -iE '[.]e[n]v|[.]pem|[.]key|-sa[.]json|credential'); then
  echo "SECRET-FILENAME — not pushed: $(printf '%s' "$names" | tr '\n' ' ')" >&2; exit 1
fi
hits=$(git diff --cached -U0 | grep -E '^\+' | grep -cE "$SECRET_RE" || true)
if [ "${hits:-0}" -gt 0 ]; then
  leaky=""
  while IFS= read -r -d '' f; do
    n=$(git diff --cached -U0 -- "$f" | grep -E '^\+' | grep -cE "$SECRET_RE" || true)
    if [ "${n:-0}" -gt 0 ]; then leaky="$leaky $f"; fi
  done < <(git diff --cached --name-only -z)
  echo "SECRET-CONTENT — not pushed:$leaky" >&2; exit 1
fi

git commit -q -m "$MSG"
for i in 1 2 3; do
  if git push -q origin HEAD:main; then echo "PUSHED $(git rev-parse --short HEAD)"; hand_back; catch_up; exit 0; fi
  git fetch origin main -q && git rebase origin/main -q || { echo "REBASE-FAILED" >&2; exit 1; }
done
echo "PUSH-FAILED" >&2; exit 1
