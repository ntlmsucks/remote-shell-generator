---
name: security-ci-guard
description: Run and interpret this repo's security CI checks (Bandit, pip-audit, gitleaks) and enforce safe subprocess/artifact hygiene; use before finalizing changes to shellgen.py or the security workflow.
---

# Security CI Guard

Use before finishing changes to `shellgen.py` or `.github/workflows/security.yml`,
and whenever a security check fails in CI. This project is authorized lab/CTF
tooling; its own security posture should stay clean.

## Workflow

1. Run the same checks as `.github/workflows/security.yml`:
   - `bandit -r . -ll`
   - `pip-audit`
   - `gitleaks detect --no-git --source . --redact` locally, or rely on
     `gitleaks/gitleaks-action@v2` in CI (it needs `GITHUB_TOKEN` and
     `actions/checkout` with `fetch-depth: 0`)
   - `scripts/run-security-checks.sh` runs all three when installed.
2. Report exact commands and results. Never claim a pass for a tool that is
   not installed, and never weaken thresholds (`-ll`, secret detection) to get
   a green check.
3. Audit code changes for:
   - argv lists passed to `subprocess.run`; no `os.system`, `shell=True`, or
     user input interpolated into shell strings
   - no hardcoded IPs, lab-specific ports, or secrets in source/docs
   - no generated payloads or binaries committed (`*.elf`, `*.exe` stay in
     `.gitignore`)
   - no execution of generated payloads or starting listeners during checks
4. Confirm `.github/workflows/security.yml` stays in sync with the Python
   version and any new dependencies, and note that the `PR before merge`
   ruleset requires the `Security Analysis` check to pass on `main` PRs.
5. If the PR includes any AI-assisted work, apply `--label ai-assisted` at PR
   creation and include `AI-assisted contribution.` in the body (`AGENTS.md`).

## Reporting

Return a short pass/fail summary with the exact commands run, any skipped
tools, and concrete remediation for failures.
