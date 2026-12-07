import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pomo


class ThemeTests(unittest.TestCase):
    def test_themes(self):
        self.assertEqual(
            set(pomo.THEMES), {"dark", "light", "dracula", "nord", "gruvbox"}
        )

    def test_hex_to_xterm(self):
        self.assertEqual(pomo.hex_to_xterm("#000000"), 16)
        self.assertEqual(pomo.hex_to_xterm("#FFFFFF"), 231)
        self.assertEqual(pomo.hex_to_xterm("#FF0000"), 196)

    def test_apply_theme(self):
        pomo.apply_theme("dracula")
        self.assertEqual(pomo.C_GREEN, "\033[38;2;80;250;123m")
        self.assertEqual(pomo.ACTIVE_THEME, "dracula")

    def test_unknown_theme_falls_back(self):
        pomo.apply_theme("nope")
        self.assertEqual(pomo.ACTIVE_THEME, "dark")


class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.old = pomo.CONFIG_FILE
        pomo.CONFIG_FILE = os.path.join(self.tmp, "config.json")

    def tearDown(self):
        pomo.CONFIG_FILE = self.old

    def test_missing(self):
        self.assertEqual(pomo.load_config(), {})

    def test_bad_json(self):
        with open(pomo.CONFIG_FILE, "w") as f:
            f.write("{")
        self.assertEqual(pomo.load_config(), {})

    def test_roundtrip(self):
        pomo.save_config({"theme": "nord"})
        self.assertEqual(pomo.load_config(), {"theme": "nord"})


class CliTests(unittest.TestCase):
    POMO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pomo.py")

    def run_pomo(self, *args, home=None):
        env = dict(os.environ)
        if home:
            env["HOME"] = home
        return subprocess.run(
            [sys.executable, self.POMO, *args],
            capture_output=True, text=True, env=env, timeout=10,
        )

    def test_version(self):
        result = self.run_pomo("--version")
        self.assertEqual(result.returncode, 0)
        self.assertIn(f"pomo {pomo.VERSION}", result.stdout)

    def test_goal_saved_in_config(self):
        home = tempfile.mkdtemp()
        result = self.run_pomo("--goal", "6", home=home)
        self.assertEqual(result.returncode, 0)
        with open(os.path.join(home, ".pomodoro_config.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["goal"], 6)

    def test_goal_rejects_zero(self):
        result = self.run_pomo("--goal", "0")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
