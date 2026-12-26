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
5. **CI as a gate.** Bandit (`-ll`), pip-audit, gitleaks, and automated tests
   must stay green on every PR to `main`; thresholds are not weakened to pass
   a check. Verification is a developer/CI concern, not extra work for the
   person generating a shell.
6. **Simplicity.** Keep `main.py` small and readable; add structure only when
   complexity genuinely demands it, and never at the cost of the fast flow.

## Current state

- `main.py`: fast interactive 5-step CLI, `user_choice()` input validation,
  `get_ip()` via `ioctl`, `msfvenom --version` preflight, argv-based
  `subprocess.run()`, writes `shell.<format>` and prints the equivalent command.
- `README.md`: usage overview; `.gitignore`: `*.elf`, `*.exe`.
- `.github/workflows/security.yml`: Bandit, pip-audit, gitleaks.
- Planned `.opencode/skills/`: project-local skills for payload-command review
  and security CI hygiene.
- No runtime dependencies, no test suite yet.
- Known correctness gaps that currently cost the user time: `RHOST` used where
  `LHOST`/`LPORT` belong, `operating_system == "linux"` never matching
  `"linux/"`, list mutation while iterating over interfaces, and port-range
  boundary mismatch.

## Direction

### 1. Make every choice produce a working command on the first try
Validate payload names and required options against `msfvenom --payload-options`
(or a checked-in matrix when msfvenom is unavailable), and fix the OS/arch/format
mapping and interface enumeration bugs. Speed comes from never having to debug
or look up a generated command.

### 2. Keep the interactive path fast while making it testable
Add pytest tests with stubbed `input()`, `subprocess.run()`, and
`fcntl.ioctl()` so all menu branches, invalid inputs, and missing-interface
cases run in CI without invoking `msfvenom` or producing real payloads. Any
future convenience (e.g. defaults you can accept with Enter, or optional
non-interactive flags) must keep the default experience as quick as today's.

### 3. Harden generation without adding steps
Keep the dry-run command preview authoritative, surface `msfvenom` stderr
clearly on failure, and handle existing output files safely — without inserting
extra prompts into the normal flow. An explicit `--dry-run` flag can exist for
inspection without being required.

### 4. Keep the documentation short
`README.md` stays a quick-start guide with an authorized-use note; `VISION.md`
explains why speed is the priority and where the boundaries are.

## Definition of done for any change

- The interactive happy path is no slower than before.
- `bandit -r . -ll`, `pip-audit`, gitleaks, and tests pass unchanged.
- Dry-run tests cover the affected menu branches and error paths.
- The printed command matches the executed argv and uses valid msfvenom options.
- No payload binaries or sensitive host details are committed.

## Ethics

For authorized security testing, labs, CTFs, and education only. The user is
responsible for having permission to test any system.
