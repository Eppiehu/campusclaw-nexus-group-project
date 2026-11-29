#!/usr/bin/env bash
# Run with a repository administrator's authenticated gh CLI.
set -euo pipefail
repo=Eppiehu/campusclaw-nexus-group-project
name="Nexus quality gate (main)"
existing=$(gh api --paginate "repos/$repo/rulesets" --jq '.[] | select(.name=="Nexus quality gate (main)") | .id')
if [[ -z "$existing" ]]; then
  gh api --method POST "repos/$repo/rulesets" --input - >/dev/null <<'JSON'
{"name":"Nexus quality gate (main)","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["refs/heads/main"],"exclude":[]}},"rules":[{"type":"required_status_checks","parameters":{"strict_required_status_checks_policy":false,"required_status_checks":[{"context":"Nexus quality gate","integration_id":15368}]}}]}
JSON
fi
gh api "repos/$repo/rules/branches/main" --jq '[.[] | select(.type=="required_status_checks") | .parameters.required_status_checks[] | select(.context=="Nexus quality gate" and .integration_id==15368)] | length' | grep -qx '[1-9][0-9]*'
echo 'Verified: main requires the GitHub Actions Nexus quality gate.'
