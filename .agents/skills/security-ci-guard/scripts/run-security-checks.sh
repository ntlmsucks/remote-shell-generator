#!/usr/bin/env bash
# Local parity for the checks in .github/workflows/security.yml.
# Reports missing tools instead of silently passing them.

set -u

status=0

run_check() {
  local name="$1"
  local cmd="$2"

  if ! command -v "${cmd%% *}" >/dev/null 2>&1; then
    echo "SKIP: $name ($cmd not installed)"
    status=1
    return
  fi

  echo "RUN: $name -> $cmd"
  if eval "$cmd"; then
    echo "PASS: $name"
  else
    echo "FAIL: $name"
    status=1
  fi
}

run_check "bandit" "bandit -r . -ll"
run_check "pip-audit" "pip-audit"
run_check "gitleaks" "gitleaks detect --no-git --source . --redact"

exit "$status"
