# Agent instructions

This is a small, speed-first helper for generating basic `msfvenom` shells in
authorized labs, CTFs, and training. Read `VISION.md` before changing anything:
**speed is the primary goal** — no cheatsheet lookup, no slow wizard, no feature
bloat. Correctness and CI checks exist to protect that speed.

## AI DISCLOSURE — MANDATORY (DO NOT SKIP)

> **Every PR or issue created with AI assistance MUST have the `ai-assisted`
> label at creation time, and a disclosure line in the body.**
>
> - Create PRs with:
>   `gh pr create --base main --head <branch> --title "..." --body "..." --label ai-assisted`
> - Include in the PR/issue body: `AI-assisted contribution.`
> - If an existing PR receives AI-assisted commits, ensure the `ai-assisted`
>   label is on it before you finish.
> - Never remove the label, hide AI involvement, or omit the disclosure.
> - The label already exists in this repo (`ai-assisted` — "AI-assisted
>   contribution (disclosed by author)").

## Read first

- `VISION.md` — purpose, scope boundaries, principles, definition of done
- `README.md` — what the tool does
- `shellgen.py` — the entire application
- `.github/workflows/security.yml` — the CI gate

## Scope and speed guardrails

- Keep the interactive happy path as fast as today: few prompts, no extra
  confirmations, no new required flags.
- Keep the menu small and fixed. Do not add exhaustive payload catalogs,
  advanced `msfvenom` options, encoders, obfuscation, or evasion features.
- Do not add listener/handler automation, target scanning, post-exploitation,
  or cross-platform generator support.
- Prefer small, focused diffs over refactors that make `shellgen.py` harder to read
  top to bottom.

## Safety rules

- **Never execute a generated payload**, start a listener/handler, or point
  generated shells at a real target. Verification is static or dry-run only.
- Build commands as argv lists passed to `subprocess.run`; never `os.system`,
  `shell=True`, or string interpolation of user input into a shell command.
- Never hardcode IPs, ports tied to a specific lab, or secrets in source/docs.
- Keep `*.elf` and `*.exe` in `.gitignore`; never commit generated binaries or
  paste sensitive host details into logs, PRs, or commits.
- This tool is for authorized testing only; don't help build anything outside
  that scope.

## Code rules (`shellgen.py`)

- Generator host is Linux (`/sys/class/net`, `SIOCGIFADDR`); keep the platform
  guard and the `msfvenom` preflight check.
- Payload option mapping must match Metasploit semantics:
  - reverse shells: `LHOST` + `LPORT`
  - bind shells: `LPORT` only
  - Windows CMD payloads: no architecture segment
  - output format: `elf` for Linux, `exe` for Windows
- Keep the printed debug command identical to the executed argv.
- Validate menu input and port bounds (1–65535); don't mutate a list while
  iterating over it.

## Verification before finishing

Run the same checks CI runs and report exact results; never claim a pass for a
tool that isn't installed:

- `bandit -r . -ll`
- `pip-audit`
- gitleaks (`gitleaks detect` locally if installed; CI runs
  `gitleaks/gitleaks-action@v2` with `GITHUB_TOKEN` and `fetch-depth: 0`)
- Dry-run tests with stubbed `input()`, `subprocess.run()`, and
  `fcntl.ioctl()` so menu branches and error paths are covered without
  invoking `msfvenom` or writing payloads

**Never weaken CI thresholds** (`-ll`, secret detection) to make a check pass.
Keep `.github/workflows/security.yml` in sync when dependencies change.

## Git and PR workflow

> **PUSHING DIRECTLY TO `main` IS IMPOSSIBLE — PRs ARE MANDATORY.**
> GitHub's `PR before merge` ruleset enforces on the default branch: pull
> request required, no force pushes (`non_fast_forward`), no branch deletion,
> and the `Security Analysis` CI check must pass before merge. There are no
> bypass actors. Do not try to bypass this with admin credentials or tokens;
> open a PR instead.

- Before editing files for each new task, run `git fetch origin` and check out
  a fresh branch from `origin/main` (e.g. `docs/...`, `fix/...`, `feat/...`, or
  `ci/...`). Keep revisions for the same task on that branch. Never commit or
  push directly to `main`.
- After verification, show the user the changes and check results. Wait for
  explicit user approval before pushing the branch and opening a PR. Once
  approved, push the branch and create the PR against `main` with the required
  AI label and disclosure. PR approval does not authorize merging.
- Use conventional commit messages matching history: `feat:`, `fix:`, `docs:`,
  `refactor:`, `ci:`, `test:`.
- Keep PRs small and single-purpose; state what changed and what was verified.
- **Apply `--label ai-assisted` when creating every PR** (see mandatory
  disclosure above). Do not merge without explicit approval.

## Human review checklist

Every PR body must include the **Human review** section from the
[PR template](.github/pull_request_template.md), including PRs created with
`gh pr create --body` or `--body-file`. Include both checkboxes unchecked
at creation. Only a human reviewer may check them.

- [ ] Changes and verification reviewed
- [ ] Merge explicitly approved

Preserve the checklist, its current state and reviewer notes when editing a PR.
Reviewing the changes and authorizing the merge are separate decisions.

## Skills

Load `.agents/skills/msfvenom-payload-review` when changing payload selection
or command construction, and `.agents/skills/security-ci-guard` before
finalizing changes to `shellgen.py` or the security workflow.
