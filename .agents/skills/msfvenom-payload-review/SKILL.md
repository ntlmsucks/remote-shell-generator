---
name: msfvenom-payload-review
description: Verify msfvenom payload names, required options, OS/arch/format mapping, and generated command correctness for shellgen.py; use when changing payload selection or command construction.
---

# msfvenom Payload Review

Use when touching `shellgen.py`'s menu options, payload/option assembly, or printed
command. Speed is this project's primary goal (`VISION.md`): validation exists to
make the first generated command work, not to add prompts or options to the CLI.

## Rules

- Read `references/msfvenom-payloads.md` for the supported combinations and
  their required options.
- Prefer read-only `msfvenom --payload-options -p <payload>` when `msfvenom` is
  installed; otherwise validate statically against the reference matrix and say
  so. Never guess option names.
- **Never execute a generated payload, start a listener/handler, or target a
  real host.** Verification is static or dry-run only.
- Keep the printed debug command identical to the executed argv list.

## Workflow

1. Enumerate every `(OS, architecture, payload type)` combination the menus in
   `shellgen.py` can produce.
2. For each combination, check:
   - payload path exists in Metasploit and matches the selected OS/architecture
   - required options are present (`LHOST` + `LPORT` for reverse, `LPORT` only
     for bind; `RHOST` is not a payload option)
   - output format and filename match the OS (`elf` for Linux, `exe` for Windows)
   - port bounds are 1–65535 and the IP comes from the selected interface
   - no user input is interpolated into a shell string; argv is passed to
     `subprocess.run`
3. Watch for these known pitfalls:
   - `operating_system` carries a trailing `/` (`"linux/"`), so compare against
     `"linux/"`, not `"linux"`
   - do not mutate `options` while iterating over it during interface filtering
   - Windows CMD payloads have no architecture segment
4. Verify changes without invoking `msfvenom` by stubbing `input()`,
   `subprocess.run()`, and `fcntl.ioctl()` to exercise each menu branch and
   error path; confirm captured argv matches the printed command.
5. Report findings with `shellgen.py` line numbers and the smallest fix that makes
   the combination work. Do not expand the menu or add advanced msfvenom options.
