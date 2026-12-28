# Remote Shell Generator

Remote Shell Generator is a Python command-line tool for cybersecurity students
working in authorized labs and CTFs. It replaces repeated lookups of
`msfvenom` syntax with a short numbered menu. The goal is to reduce typing
errors and let students compare their choices with the command printed after
a successful run.

**Use only in environments where you have explicit permission to test.**
The script writes an executable file. It never runs that file.

## Requirements and installation

The Python code uses only the standard library. The project tests run on
Python 3.12. With Git and Python 3 installed, clone the repository and check
the CLI from the project directory.

```bash
git clone https://github.com/ntlmsucks/remote-shell-generator.git
cd remote-shell-generator
python3 main.py --help
python3 main.py --version
```

These two commands exit before the environment checks. Interactive mode
requires a Linux host with `msfvenom` on the executable search path, an IPv4
interface visible through `/sys/class/net` and a writable working directory.
The script uses Linux's `SIOCGIFADDR` ioctl to read interface addresses.

## Usage and options

| Option | Behavior |
| --- | --- |
| `-h`, `--help` | Print usage and available flags, then exit. |
| `--version` | Print the script version, then exit. |
| No flags | Check the environment and start the interactive menu. |

![Terminal showing help and version output from main.py](docs/cli.png)

The menu covers the target operating system (Linux or Windows), architecture
(x64 or x86 for Linux only), shell type (reverse or bind), port (1–65535)
and local IPv4 interface. Invalid numbers repeat the current prompt.

**Existing files can be overwritten.** The script opens `shell.elf` for Linux
or `shell.exe` for Windows in the current directory before generation starts.
A failed run can leave an empty or incomplete file.

## Program flow

```mermaid
flowchart TD
    A[Parse arguments] --> B{Arguments}
    B -->|Help or version| C[Print information and exit 0]
    B -->|Unknown option| D[Print usage error and exit 2]
    B -->|None| E{Linux host and preflight complete?}
    E -->|No| F[Report environment error and exit 1]
    E -->|Yes| G[Collect and validate menu choices]
    G -->|Invalid number| G
    G -->|EOF or Ctrl+C| H[Stop prompting and exit 1 or 130]
    G -->|No IPv4 interface| F
    G -->|Valid choices| I[Write output file]
    I -->|Success| J[Print command and exit 0]
    I -->|Failure| K[Exit with an error]
```

At a prompt, end of input (EOF) closes the script with status **1**.
Pressing Ctrl+C cancels with status **130**. Some filesystem and subprocess
errors can still produce a Python traceback.

## Verification

Run the five [CLI tests](tests/test_cli.py) on Linux from the repository root.

```bash
python3 -m unittest discover -s tests
```

The tests check help, version, unknown flags, EOF and Ctrl+C. They mock
external commands, input, network access and output files. The
[GitHub Actions workflow](.github/workflows/security.yml) runs them alongside
Bandit, pip-audit and Gitleaks on pull requests to `main`.

See [VISION.md](VISION.md) for project goals, limitations and planned work,
and [AGENTS.md](AGENTS.md) for contribution and review instructions.
