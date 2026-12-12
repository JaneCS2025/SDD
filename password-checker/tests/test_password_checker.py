import contextlib
import errno
import io
import os
import select
import subprocess
import sys
import time
import unittest
from unittest import mock

from src import password_checker


class PasswordTests(unittest.TestCase):
    def test_length_boundaries(self):
        examples = [
            ("", "weak"),
            ("abcdefg", "weak"),
            ("abcdefgh", "medium"),
            ("Abcdefg1!xy", "medium"),
            ("Abcdefgh12!x", "strong"),
        ]
        for password, expected in examples:
            with self.subTest(password=password):
                self.assertEqual(password_checker.check_password(password), expected)

    def test_password_word_is_weak_regardless_of_case_or_other_rules(self):
        for password in ("password", "prePASSwordPost", "Password12!x"):
            with self.subTest(password=password):
                self.assertEqual(password_checker.check_password(password), "weak")

    def test_strong_password_requires_each_character_type(self):
        examples = [
            "abcdefgh12!x",
            "ABCDEFGH12!X",
            "Abcdefghij!x",
            "Abcdefgh12xy",
            "Abcdefgh12 x",
        ]
        for password in examples:
            with self.subTest(password=password):
                self.assertEqual(password_checker.check_password(password), "medium")

    def test_whitespace_is_counted_but_is_not_a_symbol(self):
        self.assertEqual(password_checker.check_password("Abcdefgh12 \t"), "medium")
        self.assertEqual(password_checker.check_password("Abcdefgh1!  "), "strong")

    def test_unicode_letters_and_numbers(self):
        self.assertEqual(password_checker.check_password("Éabcdefghi½!"), "strong")
        self.assertEqual(password_checker.check_password("Éabcdefghi½ "), "medium")

    def test_function_has_no_input_output_or_external_access(self):
        output = io.StringIO()
        errors = io.StringIO()
        with (
            mock.patch("builtins.input", side_effect=AssertionError("input called")),
            mock.patch("builtins.open", side_effect=AssertionError("file opened")),
            mock.patch("socket.socket", side_effect=AssertionError("network used")),
            contextlib.redirect_stdout(output),
            contextlib.redirect_stderr(errors),
        ):
            result = password_checker.check_password("Abcdefgh12!x")
        self.assertEqual(result, "strong")
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(errors.getvalue(), "")


class TerminalTests(unittest.TestCase):
    def run_main(self, side_effect):
        output = io.StringIO()
        errors = io.StringIO()
        with (
            mock.patch.object(password_checker.getpass, "getpass", side_effect=side_effect),
            contextlib.redirect_stdout(output),
            contextlib.redirect_stderr(errors),
        ):
            status = password_checker.main()
        return status, output.getvalue(), errors.getvalue()

    def test_prints_rating_not_password(self):
        status, output, errors = self.run_main(lambda prompt: "Abcdefgh12!x")
        self.assertEqual(status, 0)
        self.assertIn("strong", output)
        self.assertNotIn("Abcdefgh12!x", output + errors)

    def test_unavailable_hidden_input_stops_before_visible_read(self):
        with mock.patch.object(password_checker.getpass, "_raw_input") as visible_read:
            status, output, errors = self.run_main(password_checker.getpass.fallback_getpass)
        visible_read.assert_not_called()
        self.assertNotEqual(status, 0)
        self.assertEqual(output, "")
        self.assertTrue(errors.strip())

    def test_end_of_input_and_interrupt_are_errors(self):
        for failure in (EOFError, KeyboardInterrupt):
            with self.subTest(failure=failure):
                status, output, errors = self.run_main(failure)
                self.assertNotEqual(status, 0)
                self.assertEqual(output, "")
                self.assertTrue(errors.strip())

    @unittest.skipUnless(os.name == "posix", "requires a POSIX session")
    def test_no_terminal_fails_without_exposing_input(self):
        script = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "src", "password_checker.py"
        )
        result = subprocess.run(
            [sys.executable, script],
            input="Example12!xx\n",
            text=True,
            capture_output=True,
            start_new_session=True,
            timeout=10,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("cannot hide", result.stderr)
        self.assertNotIn("Example12!xx", result.stderr)

    @unittest.skipUnless(os.name == "posix", "requires a POSIX pseudo-terminal")
    def test_real_terminal_hides_input_and_shows_ratings(self):
        import pty

        script = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "src", "password_checker.py"
        )
        examples = (
            ("short", "weak"),
            ("Password12!x", "weak"),
            ("abcdefgh", "medium"),
            ("Abcdefgh12!x", "strong"),
        )
        for password, expected in examples:
            with self.subTest(expected=expected):
                pid, terminal = pty.fork()
                if pid == 0:
                    os.execv(sys.executable, (sys.executable, script))

                output = b""
                finished = False
                try:
                    deadline = time.monotonic() + 10
                    while b":" not in output and time.monotonic() < deadline:
                        ready, _, _ = select.select([terminal], [], [], 0.1)
                        if ready:
                            output += os.read(terminal, 4096)
                    self.assertIn(b":", output, "password prompt did not appear")
                    os.write(terminal, password.encode() + b"\n")
                    terminal_open = True
                    while time.monotonic() < deadline:
                        ready, _, _ = select.select(
                            [terminal] if terminal_open else [], [], [], 0.1
                        )
                        if ready:
                            try:
                                chunk = os.read(terminal, 4096)
                            except OSError as error:
                                if error.errno != errno.EIO:
                                    raise
                                chunk = b""
                            if not chunk:
                                terminal_open = False
                            else:
                                output += chunk
                        if not finished:
                            child, status = os.waitpid(pid, os.WNOHANG)
                            if child:
                                finished = True
                                self.assertEqual(os.waitstatus_to_exitcode(status), 0)
                        if finished and not terminal_open:
                            break
                    self.assertTrue(finished, "checker did not finish")
                    self.assertIn(expected.encode(), output.lower())
                    self.assertNotIn(password.encode(), output)
                finally:
                    os.close(terminal)
                    if not finished:
                        os.kill(pid, 9)
                        os.waitpid(pid, 0)


if __name__ == "__main__":
    unittest.main()
