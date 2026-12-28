# Vision

## Primary goal: speed

**Speed is the main function of this tool.** The point is to go from "I need a
basic shell" to a generated payload in seconds, without stopping to look up an
`msfvenom` cheatsheet, memorize payload paths, or remember which options a
payload needs. A handful of numbered choices replaces the manual command lookup,
option syntax, and trial-and-error that come with invoking `msfvenom` directly.

Nothing added to this project should make the common path slower. Validation,
safety checks, and tests should run in CI or happen quietly on the user's behalf
— not turn the script into a slow wizard full of extra prompts.

## North star

Be the fastest, simplest helper for generating basic Metasploit `msfvenom`
shell payloads in authorized lab, CTF, and security-training environments.
Pick OS, architecture, payload type, port, and interface; get a working payload
and a printed command showing exactly what was run, with zero cheatsheet lookup.

This is a speed-focused learning and lab utility, not an evasion framework.

## Scope

**In scope**
- Linux host execution (the generator relies on `/sys/class/net` and
  `SIOCGIFADDR`), targeting Linux or Windows payloads.
- Fast interactive numbered menus for OS, architecture, payload type, port,
  and network interface, with a small fixed set of basic shell choices.
- Correct, validated `msfvenom` payload names and option pairs for every
  selectable combination, so the first generated command actually works.
- Safe-by-default command construction, quick preflight checks, and
  CI-enforced security hygiene.

**Out of scope**
- Exhaustive payload catalogs, advanced `msfvenom` options, or anything that
  requires consulting documentation to use.
- Evasion, encoders, obfuscation, and AV/EDR bypass.
- Listener/handler automation or post-exploitation tooling.
- Automatically selecting remote targets or scanning networks.
- Shipping prebuilt payload binaries or cross-platform generator support.
- Growing into a general-purpose payload framework.

## Principles

1. **Speed first.** Optimize for the shortest path from intent to a working
   basic shell: few prompts, sensible defaults, no cheatsheet, no unnecessary
   flags or confirmation steps on the happy path.
2. **Correctness protects speed.** A broken payload command is the slowest
   outcome of all — it sends the user back to the cheatsheet and debugging.
   Every menu combination must map to a real `msfvenom` payload with the right
   options (`LHOST` for reverse shells, `LPORT` for bind shells, no architecture
   segment for Windows CMD payloads) and the right output format (`elf` for
   Linux, `exe` for Windows).
3. **Transparency.** Print the exact command corresponding to what is executed;
   the preview and the argv list must never diverge, so the command can be
   copied or tweaked without lookups.
4. **Safe by default, without friction.** Build argv lists, never shell
   strings; never execute a generated payload; keep generated binaries out of
   git via `.gitignore`. Cheap preflight checks (`msfvenom`, Linux host,
   IPv4 interfaces) fail fast before anything is written.
5. **CI as a gate.** Require the Security Analysis job to pass before
   merging. Keep the existing security thresholds in place.
6. **Simplicity.** Keep `shellgen.py` small and readable.

## Current behavior

[shellgen.py](shellgen.py) uses the Python standard library. The interactive flow
requires Linux and an installed `msfvenom`. Help (`-h`, `--help`) and
`--version` exit before preflight or prompts. Unknown options return status 2.

The menus accept ports from 1 through 65535 and list interfaces with IPv4
addresses. The script writes `shell.elf` or `shell.exe` and prints the
equivalent command after success. Both file types are ignored by Git.

## Security checks

The [workflow](.github/workflows/security.yml) runs on pull requests targeting
`main` and pushes to `main`. It also runs [CLI tests](tests/test_cli.py) for help,
version, unknown flags, EOF and keyboard interruption.

| Check | What it covers | Limits |
| --- | --- | --- |
| `bandit -r . -ll` | Scans Python code for risky patterns of medium or high severity. | Low-severity findings do not block CI. Static analysis cannot verify runtime behavior. |
| `pip-audit` | Checks installed Python packages in the CI environment against known vulnerabilities. | It does not assess system tools such as `msfvenom` or undisclosed vulnerabilities. |
| Gitleaks | Checks Git changes for potential secrets using detection rules. Checkout fetches full history. | Rules can miss secrets or flag harmless text. A match alone cannot establish whether a credential is active. |

[All three steps passed](https://github.com/ntlmsucks/remote-shell-generator/actions/runs/52141288953)
in one run. Separate runs failed at the
[Bandit step](https://github.com/ntlmsucks/remote-shell-generator/actions/runs/51934874053)
and the [Gitleaks step](https://github.com/ntlmsucks/remote-shell-generator/actions/runs/51954489177).
No failed pip-audit step was found in the workflow runs reviewed for #42.
A failed step alone does not establish the cause.

## Agent review and human approval

Follow [AGENTS.md](AGENTS.md) for the full review process.

- Use [msfvenom-payload-review](.agents/skills/msfvenom-payload-review/SKILL.md)
  when changing payload selection or command construction.
- Use [security-ci-guard](.agents/skills/security-ci-guard/SKILL.md) before
  finalizing changes to `shellgen.py` or the security workflow.

Show the diff and check results to the user. Record findings, fixes, skipped
checks and remaining uncertainty in the PR description without sensitive data.
Keep explicit human approval to push and open the PR in the review conversation.
Create AI-assisted PRs and issues with the `ai-assisted` label and the line
`AI-assisted contribution.` in the body. Record separate explicit human
approval to merge in the conversation or PR before merging.

## Planned work

- Add automated dry-run tests for menu choices and error paths using stubbed
  input, subprocesses and interface queries. Run them in CI.
- Improve error reporting and protect existing output files from accidental
  overwrites. Consider an optional `--dry-run` flag for previewing commands.

## Definition of done for any change

- The interactive happy path is no slower than before.
- `bandit -r . -ll`, `pip-audit`, and Gitleaks pass at existing thresholds.
- Dry-run tests cover the affected menu branches and error paths.
- The printed command matches the executed argv and uses valid msfvenom options.
- No payload binaries or sensitive host details are committed.

## Ethics

For authorized security testing, labs, CTFs, and education only. The user is
responsible for having permission to test any system.
