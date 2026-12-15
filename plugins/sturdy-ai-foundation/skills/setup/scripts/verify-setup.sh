#!/usr/bin/env bash
# verify-setup.sh: checks a freshly set-up AIOS and prints one PASS/FAIL line per check.
# Run from EACH AIOS repo's root:  bash verify-setup.sh [--personal <brain-folder-name>]
# Brains are folders tracked by the repo (standard since 9 Dec 2026). A brain folder with its own .git
# (the older repo-per-brain shape) is still checked the old way, so the script works on both.
# Exit 0 = every check passed, 1 = at least one FAIL. Read-only: it never writes or pushes.
# Needs git, python3 and gh (logged in). It never reads the dotenv file.
set -uo pipefail
ROOT="$(pwd)"
PERSONAL="personal"
[[ "${1:-}" == "--personal" ]] && PERSONAL="${2:-personal}"
fails=0
ok()   { echo "PASS  $*"; }
bad()  { echo "FAIL  $*"; fails=$((fails+1)); }
check(){ if eval "$2" >/dev/null 2>&1; then ok "$1"; else bad "$1"; fi; }

# ── Files the wizard must have written ──
for f in CLAUDE.md BRAINS.md AGENTS.md index.md Home.md README.md .gitignore .claude/settings.json \
         os/handoff.md os/connections.md os/aios-intake.md os/decisions/log.md raw/README.md brains/README.md \
         os/references/brain-conventions.md os/references/cloud-environment.md os/references/voice.md \
         os/context/about-me.md os/cloud-env/setup.sh; do
  check "file exists: $f" "[ -s '$f' ]"
done

# The personal repo carries the claude.ai profile text
[ -d "brains/$PERSONAL" ] && check "file exists: os/context/claude-account-instructions.md (personal repo)" "[ -s os/context/claude-account-instructions.md ]"

# ── No template placeholders left behind ──
left=$(grep -rlE '\{\{[A-Z][A-Z0-9_]*\}\}' --include='*.md' --include='*.json' --include='*.sh' --include='*.plist' \
       CLAUDE.md BRAINS.md index.md Home.md README.md .claude os brains/*/README.md brains/*/CLAUDE.md brains/*/index.md 2>/dev/null | head -5)
[ -z "$left" ] && ok "no unresolved {{PLACEHOLDERS}}" || bad "unresolved placeholders in: $left"

# ── CLAUDE.md names its paired design system (setup Step 8b) ──
check "CLAUDE.md names its design system" "grep -q '^\*\*Design system: .*applies to every artifact' CLAUDE.md"
grep -q '^\*\*Design system: .*claude\.ai/' CLAUDE.md 2>/dev/null || echo "NOTE  design system line has no artifact link yet (setup Step 8b)"

# ── connections.md carries the routing rule and the partner-access section ──
check "connections.md has the routing rule" "grep -q 'Use the first route' os/connections.md"
check "connections.md has a Partner access section" "grep -q '^## Partner access' os/connections.md"

# ── Settings: deny rules + marketplace with auto-update ──
check "settings: dotenv read is denied" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert 'Read(./**/.env)' in d['permissions']['deny']\""
check "settings: marketplace auto-update on" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert d['extraKnownMarketplaces']['sturdyai-stable']['autoUpdate'] is True\""
check "settings: marketplace on the stable channel" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert d['extraKnownMarketplaces']['sturdyai-stable']['source'].get('ref')=='stable'\""
check "settings: plugin enabled" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert d['enabledPlugins']['sturdy-ai-foundation@sturdyai-stable'] is True\""
# Background updates never prompt: git must supply the GitHub login from its credential helper (gh auth setup-git).
# This mimics that: prompts off, so it passes only if a stored credential is used. No token is read or printed.
check "git can reach the marketplace without prompting (background auto-update)" "GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/usr/bin/true git ls-remote --exit-code https://github.com/sturdyai/sturdy-ai.git refs/heads/stable"

# ── Git: the AIOS repo ──
check "AIOS is a git repo with an origin" "git remote get-url origin"
check "AIOS has nothing unpushed" "[ -z \"\$(git log origin/main..HEAD 2>/dev/null)\" ] && git rev-parse origin/main"
check "AIOS working tree clean" "[ -z \"\$(git status --porcelain)\" ]"
slug=$(git remote get-url origin 2>/dev/null | sed -E 's#(\.git)?$##; s#.*github.com[:/]##')
vis=$(gh repo view "$slug" --json visibility -q .visibility 2>/dev/null)
[ "$vis" = "PRIVATE" ] && ok "AIOS repo $slug is PRIVATE" || bad "AIOS repo $slug visibility: ${vis:-unknown} (must be PRIVATE)"

# ── Brains: folders tracked by this repo (or, older shape, a nested repo of their own) ──
n=0
for d in brains/*/; do
  [ -d "$d" ] || continue
  name=$(basename "$d"); n=$((n+1)); d=${d%/}
  check "brain $name: has README, index, log, wiki, raw, outputs" "[ -f '$d/README.md' ] && [ -f '$d/index.md' ] && [ -f '$d/log.md' ] && [ -d '$d/wiki' ] && [ -d '$d/raw' ] && [ -d '$d/outputs' ]"
  if [ -e "$d/.git" ]; then
    check "brain $name (own repo): nothing unpushed" "[ -z \"\$(git -C '$d' log origin/main..HEAD 2>/dev/null)\" ] && git -C '$d' rev-parse origin/main"
    bslug=$(git -C "$d" remote get-url origin 2>/dev/null | sed -E 's#(\.git)?$##; s#.*github.com[:/]##')
    bvis=$(gh repo view "$bslug" --json visibility -q .visibility 2>/dev/null)
    [ "$bvis" = "PRIVATE" ] && ok "brain $name repo $bslug is PRIVATE" || bad "brain $name repo $bslug visibility: ${bvis:-unknown} (must be PRIVATE)"
  else
    check "brain $name: tracked by this repo" "git ls-files --error-unmatch '$d/index.md'"
    check "brain $name: not ignored" "! git check-ignore -q '$d/index.md'"
  fi
done
[ "$n" -gt 0 ] && ok "$n brain(s) under brains/" || bad "no brains under brains/"

# ── Every brain in BRAINS.md is on disk ──
# Folder column: `brains/<name>/` (this repo) or `../<repo>/brains/<name>/` (a sibling AIOS repo).
folders=$(awk -F'|' '/^\| .* \| `(\.\.\/[^`]*\/)?brains\// {gsub(/[` ]/,"",$3); print $3}' BRAINS.md)
missing=$(echo "$folders" | grep -v '^\.\./' | while read -r p; do [ -z "$p" ] || [ -d "$p" ] || echo "$p"; done)
[ -z "$missing" ] && ok "every brain BRAINS.md places in this repo exists" || bad "BRAINS.md lists missing folders: $missing"
sib=$(echo "$folders" | grep '^\.\./' | while read -r p; do [ -d "$p" ] || echo "$p"; done)
[ -z "$sib" ] || echo "NOTE  sibling repo not cloned beside this one (fine in a single-repo cloud session): $sib"

# ── Cloud readiness (os/references/cloud-readiness.md): a NOTE, never a FAIL ──
# Scripts, hooks and skills that name a machine path break in cloud sessions. Files marked "Mac only:" are skipped.
MACPATH='/Users/[A-Za-z0-9._-]+/|/opt/homebrew/|/Applications/'
mp=$(grep -rlE "$MACPATH" --include='*.sh' --include='*.py' --include='*.md' --include='*.json' \
     os/bin os/cloud-env .claude brains/*/.claude 2>/dev/null | grep -v 'settings.local.json' \
     | while read -r f; do
         grep -q 'Mac only:' "$f" && continue
         grep -v '/Users/you/' "$f" | grep -qE "$MACPATH" && echo "$f"
       done | head -5)
[ -z "$mp" ] && ok "cloud-ready: no machine paths in scripts, hooks or skills" || echo "NOTE  machine paths (fix or mark 'Mac only: <reason>', see os/references/cloud-readiness.md): $(echo $mp)"

echo "----"
[ "$fails" -eq 0 ] && { echo "ALL CHECKS PASSED"; exit 0; } || { echo "$fails CHECK(S) FAILED"; exit 1; }
