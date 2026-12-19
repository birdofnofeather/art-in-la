#!/usr/bin/env bash
# Starts Claude's automatic fixer: the scheduled task "Art in LA: auto-fix
# GitHub errors" at claude.ai/code/routines, through its API trigger.
#
#   start-claude-fixer.sh <file with the error report>
#
# Needs FIXER_TOKEN (the repository secret CLAUDE_FIXER_TOKEN: the task's API
# token). Prints ONE plain-English line that says whether the fixer started,
# so the caller can add it to the alert the owner gets by email.
# Exit code: 0 started, 1 not started. Never silent.
set -u
FIRE_URL="https://api.anthropic.com/v1/claude_code/routines/trig_01YX8YUM7EWhTgyAwF6VdQaf/fire"
report_file="${1:?give the file with the error report}"

if [ -z "${FIXER_TOKEN:-}" ]; then
  line="Claude's automatic fixer did NOT start: the repository secret CLAUDE_FIXER_TOKEN is missing (GitHub: Settings > Secrets and variables > Actions). The daily fixer run at 9:13 PM Pacific still checks this."
  echo "::error::$line" >&2
  echo "$line"
  exit 1
fi

body=$(head -c 60000 "$report_file" | jq -Rs '{text: .}')
out=$(mktemp)
code=$(curl -sS -o "$out" -w '%{http_code}' --max-time 30 -X POST "$FIRE_URL" \
  -H "Authorization: Bearer $FIXER_TOKEN" \
  -H "anthropic-beta: experimental-cc-routine-2026-04-01" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d "$body") || code=000

if [ "$code" -ge 200 ] && [ "$code" -lt 300 ]; then
  url=$(jq -r '.claude_code_session_url // empty' "$out" 2>/dev/null)
  echo "Claude's automatic fixer started. Follow its run here: ${url:-no link was returned}"
  exit 0
fi

case "$code" in
  401|403) hint=" The token is wrong or was replaced: make a new API token for the task at claude.ai/code/routines and save it again as CLAUDE_FIXER_TOKEN." ;;
  429) hint=" Too many fixer runs this hour. The daily fixer run at 9:13 PM Pacific still checks this." ;;
  *) hint="" ;;
esac
line="Claude's automatic fixer did NOT start: the fixer service answered HTTP $code.$hint"
echo "::error::$line $(head -c 300 "$out")" >&2
echo "$line"
exit 1
