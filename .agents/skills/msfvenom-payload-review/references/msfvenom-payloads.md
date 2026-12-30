# Supported msfvenom combinations

Reference for the small, fixed basic-shell menu in `shellgen.py`. Confirm with
`msfvenom --payload-options -p <payload>` when msfvenom is installed.

| OS choice | Arch choice | Payload choice | msfvenom payload | Required options | Format |
| --- | --- | --- | --- | --- | --- |
| linux | x64 | shell_reverse_tcp | `linux/x64/shell_reverse_tcp` | `LHOST`, `LPORT` | `elf` |
| linux | x86 | shell_reverse_tcp | `linux/x86/shell_reverse_tcp` | `LHOST`, `LPORT` | `elf` |
| linux | x64 | shell_bind_tcp | `linux/x64/shell_bind_tcp` | `LPORT` | `elf` |
| linux | x86 | shell_bind_tcp | `linux/x86/shell_bind_tcp` | `LPORT` | `elf` |
| windows | (none) | shell_reverse_tcp | `windows/shell_reverse_tcp` | `LHOST`, `LPORT` | `exe` |
| windows | (none) | shell_bind_tcp | `windows/shell_bind_tcp` | `LPORT` | `exe` |

## Option notes

- `LHOST` is the address the reverse shell connects back to; `LPORT` is the
  port. For bind shells, the payload listens on `LPORT` and `LHOST` is not used.
- `RHOST` is a handler/exploit option, **not** an option for these payloads;
  passing it to `msfvenom` produces an invalid or ignored option.
- Windows CMD payloads are arch-less: the payload path has no `x64`/`x86`
  segment.
- `elf` is written as `shell.elf`; `exe` is written as `shell.exe`. Both are
  ignored by `.gitignore`.
- These are single-stage `shell_*_tcp` payloads; do not substitute staged
  `shell/reverse_tcp` paths without updating the menu and reference together.
