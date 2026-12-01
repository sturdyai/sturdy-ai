#!/usr/bin/env bash
# PreToolUse hook (Bash matcher): block any Bash command that reads a real secrets file
# (the dotenv file or the Cloudflare dev-vars file), whatever tool it is wrapped in
# (cat, grep, head, sed, node -e, python -c, source...).
# The .example / .sample / .template variants stay allowed: they hold placeholders only.
#
# Why a hook as well as deny rules: deny rules cover the Read tool; a shell command can still
# cat the file. This closes that gap. No jq dependency (macOS does not ship jq).
input=$(cat)
[ -z "$input" ] && exit 0

# Pull the command text out of the hook's JSON. python3 ships with macOS developer tools;
# if it is missing, scan the whole payload instead (slightly stricter, never looser).
cmd=$(printf '%s' "$input" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
[ -z "$cmd" ] && cmd="$input"

block=0
if echo "$cmd" | grep -qE '\.env([^A-Za-z]|$)' && ! echo "$cmd" | grep -qE '\.env\.(example|sample|template)([^A-Za-z]|$)'; then block=1; fi
if echo "$cmd" | grep -qE '\.dev\.vars([^A-Za-z]|$)' && ! echo "$cmd" | grep -qE '\.dev\.vars\.(example|sample|template)([^A-Za-z]|$)'; then block=1; fi

if [ "$block" = "1" ]; then
  echo '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"Blocked: this command touches a real secrets file (dotenv or dev-vars). Never read secrets through Bash. Use the .example file, or ask the owner to paste the value in chat."}}'
fi
exit 0
