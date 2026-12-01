#!/usr/bin/env bash
# verify-setup.sh: checks a freshly set-up AIOS and prints one PASS/FAIL line per check.
# Run from the AIOS root:  bash verify-setup.sh [--personal <brain-folder-name>]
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
         os/references/brain-conventions.md os/references/voice.md os/context/about-me.md \
         os/cloud-env/setup.sh os/context/claude-account-instructions.md; do
  check "file exists: $f" "[ -s '$f' ]"
done

# ── No template placeholders left behind ──
left=$(grep -rlE '\{\{[A-Z][A-Z0-9_]*\}\}' --include='*.md' --include='*.json' --include='*.sh' --include='*.plist' \
       CLAUDE.md BRAINS.md index.md Home.md README.md .claude os brains/*/README.md brains/*/CLAUDE.md 2>/dev/null | head -5)
[ -z "$left" ] && ok "no unresolved {{PLACEHOLDERS}}" || bad "unresolved placeholders in: $left"

# ── connections.md carries the routing rule and the partner-access section ──
check "connections.md has the routing rule" "grep -q 'Use the first route' os/connections.md"
check "connections.md has a Partner access section" "grep -q '^## Partner access' os/connections.md"

# ── Settings: deny rules + marketplace with auto-update ──
check "settings: dotenv read is denied" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert 'Read(./**/.env)' in d['permissions']['deny']\""
check "settings: marketplace auto-update on" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert d['extraKnownMarketplaces']['sturdyai']['autoUpdate'] is True\""
check "settings: marketplace on the stable channel" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert d['extraKnownMarketplaces']['sturdyai']['source'].get('ref')=='stable'\""
check "settings: plugin enabled" "python3 -c \"import json;d=json.load(open('.claude/settings.json'));assert d['enabledPlugins']['sturdy-ai@sturdyai'] is True\""
# Background updates never prompt: git must supply the GitHub login from its credential helper (gh auth setup-git).
# This mimics that: prompts off, so it passes only if a stored credential is used. No token is read or printed.
check "git can reach the private marketplace without prompting (background auto-update)" "GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/usr/bin/true git ls-remote --exit-code https://github.com/sturdyai/sturdy-ai.git refs/heads/stable"

# ── Git: the AIOS repo ──
check "AIOS is a git repo with an origin" "git remote get-url origin"
check "AIOS has nothing unpushed" "[ -z \"\$(git log origin/main..HEAD 2>/dev/null)\" ] && git rev-parse origin/main"
check "AIOS working tree clean" "[ -z \"\$(git status --porcelain)\" ]"
slug=$(git remote get-url origin 2>/dev/null | sed -E 's#(\.git)?$##; s#.*github.com[:/]##')
vis=$(gh repo view "$slug" --json visibility -q .visibility 2>/dev/null)
[ "$vis" = "PRIVATE" ] && ok "AIOS repo $slug is PRIVATE" || bad "AIOS repo $slug visibility: ${vis:-unknown}"

# ── Brains: each is its own private repo, cloned, ignored by the AIOS repo ──
n=0
for d in brains/*/; do
  [ -d "$d" ] || continue
  name=$(basename "$d"); n=$((n+1))
  check "brain $name: is its own git repo" "git -C '$d' rev-parse --git-dir"
  check "brain $name: has README, index, log, wiki, raw, outputs" "[ -f '$d/README.md' ] && [ -f '$d/index.md' ] && [ -f '$d/log.md' ] && [ -d '$d/wiki' ] && [ -d '$d/raw' ] && [ -d '$d/outputs' ]"
  check "brain $name: AIOS repo ignores it" "git check-ignore -q '$d/index.md'"
  check "brain $name: nothing unpushed" "[ -z \"\$(git -C '$d' log origin/main..HEAD 2>/dev/null)\" ] && git -C '$d' rev-parse origin/main"
  bslug=$(git -C "$d" remote get-url origin 2>/dev/null | sed -E 's#(\.git)?$##; s#.*github.com[:/]##')
  bvis=$(gh repo view "$bslug" --json visibility -q .visibility 2>/dev/null)
  if [ "$name" = "$PERSONAL" ]; then
    [ "$bvis" = "PRIVATE" ] && ok "personal brain $bslug is PRIVATE" || bad "personal brain $bslug visibility: ${bvis:-unknown} (must be PRIVATE)"
  else
    [ -n "$bvis" ] && ok "brain $name repo $bslug exists ($bvis)" || bad "brain $name repo $bslug not found"
  fi
done
[ "$n" -gt 0 ] && ok "$n brain(s) cloned under brains/" || bad "no brains under brains/"

# ── Every brain in BRAINS.md is on disk ──
missing=$(awk -F'|' '/^\| .* \| `brains\// {gsub(/[` ]/,"",$3); print $3}' BRAINS.md | while read -r p; do [ -d "$p" ] || echo "$p"; done)
[ -z "$missing" ] && ok "every brain in BRAINS.md is cloned" || bad "BRAINS.md lists missing folders: $missing"

echo "----"
[ "$fails" -eq 0 ] && { echo "ALL CHECKS PASSED"; exit 0; } || { echo "$fails CHECK(S) FAILED"; exit 1; }
