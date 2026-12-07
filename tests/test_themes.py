import os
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


if __name__ == "__main__":
    unittest.main()
