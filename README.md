# Remote Shell Generator

Remote Shell Generator is a Python command-line wrapper for `msfvenom`.
It puts common reverse and bind shell choices in a short numbered menu
so users can skip manual syntax lookups in authorized labs and CTFs.

Use it only in environments where you have permission to test.

## Requirements and installation

The Python script uses only the standard library. Clone the repository
and run the information commands from its root directory.

```sh
git clone https://github.com/ntlmsucks/remote-shell-generator.git
cd remote-shell-generator
python3 main.py --help
python3 main.py --version
```

Python 3.12 is the version used in CI. Both commands above exit before
the Linux and external dependency checks.

Interactive mode requires a Linux host, access to Linux network interfaces,
and the external `msfvenom` executable. The host requirement applies even
when Windows is selected in the menu.

The menu asks for the target system (Linux or Windows), architecture
(x64 or x86 for Linux only), shell type (reverse or bind), port (1–65535)
and local IPv4 interface. The script lists interfaces from `/sys/class/net`
and checks their IPv4 addresses with `SIOCGIFADDR`.

The working directory must be writable. The script writes `shell.elf` for
Linux or `shell.exe` for Windows. On success it prints the equivalent
command. It never runs the generated file.

> **Overwrite warning**
> The script opens its output file in the current directory before generation
> completes. An existing file with the same name can be truncated even if
> generation fails.

## Command-line options

| Option | Behavior |
| --- | --- |
| `-h`, `--help` | Print usage and the available flags, then exit. |
| `--version` | Print the script name and version, then exit. |
| No arguments | Run startup checks and open the interactive menu. |

![Help and version output from main.py, showing both supported flags and version 0.1.0](docs/cli.png)

## Program flow

```mermaid
flowchart TD
    A[Parse arguments] --> B{Arguments}
    B -->|Help or version| C[Print information and exit 0]
    B -->|Unknown argument| D[Print usage error and exit 2]
    B -->|None| E{Linux host?}
    E -->|No| F[Report error and exit 1]
    E -->|Yes| G{Dependency check}
    G -->|Missing or timed out| F
    G -->|Command returned| H[Prompt for input]
    H -->|Invalid number| H
    H -->|Input closed| F
    H -->|Ctrl+C| I[Cancel and exit 130]
    H -->|No IPv4 interfaces| F
    H -->|Selections complete| J[Open output file and run generator]
    J -->|Success| K[Print command and exit]
    J -->|Failure| L[Python raises an exception]
```

## Verification

Run the CLI tests from the repository root with Python 3.12.

```sh
python3 -m unittest discover -s tests
```

The [tests](tests/test_cli.py) check help, version, unknown arguments,
closed input, and keyboard interruption. They mock external commands,
network queries, and file access. They do not verify generated files.

The [security workflow](.github/workflows/security.yml) also runs Bandit,
pip-audit, and Gitleaks on pull requests to `main` and pushes to `main`.
See [VISION.md](VISION.md) for project scope and [AGENTS.md](AGENTS.md)
for contribution and review guidelines.
