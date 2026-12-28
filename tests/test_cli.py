"""Exercise the CLI in process without running external commands."""

import io
import runpy
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "shellgen.py"


class CliTests(unittest.TestCase):
    def run_cli(self, *args, interrupt=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        # A second prompt must stop even if the script catches Exception.
        inputs = [interrupt, KeyboardInterrupt] if interrupt else [KeyboardInterrupt]
        with (
            patch("sys.argv", [str(SCRIPT), *args]),
            patch("platform.system", return_value="Linux"),
            patch("builtins.input", side_effect=inputs) as prompt,
            patch("subprocess.run") as run,
            patch("socket.socket") as socket,
            patch("fcntl.ioctl") as ioctl,
            patch("builtins.open") as files,
            redirect_stdout(stdout),
            redirect_stderr(stderr),
            self.assertRaises(SystemExit) as exit_context,
        ):
            runpy.run_path(str(SCRIPT), run_name="__main__")

        socket.assert_not_called()
        ioctl.assert_not_called()
        files.assert_not_called()
        if interrupt:
            prompt.assert_called_once()
            run.assert_called_once()
        else:
            prompt.assert_not_called()
            run.assert_not_called()

        code = exit_context.exception.code
        # Python prints a string passed to sys.exit and returns status 1.
        if isinstance(code, str):
            print(code, file=stderr)
            code = 1
        return code, stdout.getvalue(), stderr.getvalue()

    def test_import_has_no_side_effects(self):
        with (
            patch("sys.argv", [str(SCRIPT), "--invalid"]),
            patch("builtins.input") as prompt,
            patch("subprocess.run") as run,
            patch("builtins.open") as files,
        ):
            module = runpy.run_path(str(SCRIPT))

        self.assertTrue(callable(module["main"]))
        prompt.assert_not_called()
        run.assert_not_called()
        files.assert_not_called()

    def test_help(self):
        code, out, err = self.run_cli("--help")
        self.assertEqual((code, err), (0, ""))
        for expected in ("usage:", "--help", "--version"):
            self.assertIn(expected, out)

    def test_version(self):
        self.assertEqual(self.run_cli("--version"), (0, "shellgen.py 0.1.0\n", ""))

    def test_unknown_flag(self):
        code, out, err = self.run_cli("--invalid")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("usage:", err)
        self.assertIn("--invalid", err)

    def test_eof(self):
        code, _, err = self.run_cli(interrupt=EOFError)
        self.assertEqual((code, err.strip()), (1, "Input closed."))

    def test_keyboard_interrupt(self):
        code, _, err = self.run_cli(interrupt=KeyboardInterrupt)
        self.assertEqual((code, err.strip()), (130, "Cancelled."))
