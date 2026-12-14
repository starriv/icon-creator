import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "icon-creator"
sys.path.insert(0, str(SKILL / "scripts"))
import apple_icon
import styles


class StyleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.env = dict(os.environ, XDG_CONFIG_HOME=temp.name)
        self.addCleanup(setattr, styles, "USER", styles.USER)
        styles.USER = self.root / "icon-creator/styles"

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", SKILL / "scripts/styles.py", *args],
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        return result.stdout.strip()

    def test_selection(self):
        self.assertEqual(self.cli("default"), "3d-glassmorphism")
        self.assertIn("Apple Liquid Glass", self.cli("show"))
        path = Path(self.cli("create", "paper-cut"))
        path.write_text("# Paper")
        self.assertIn("# Paper", self.cli("show", "paper-cut"))
        self.assertIn("Apple Liquid Glass", self.cli("show"))
        self.cli("default", "paper-cut")
        self.assertIn("# Paper", self.cli("show"))
        self.cli("show", "3d-glassmorphism")
        self.assertEqual(self.cli("default"), "paper-cut")
        self.assertIn("* paper-cut", self.cli("list"))
        self.cli("default", "3d-glassmorphism")
        self.assertIn("Apple Liquid Glass", self.cli("show"))

    def test_copy(self):
        path = Path(self.cli("create", "frosted", "--from", "3d-glassmorphism"))
        self.assertEqual(len(list(path.parent.glob("*.webp"))), 6)
        path.write_text("# Frosted")
        self.assertNotIn("# Frosted", self.cli("show"))
        for key in ("../test", "3d-glassmorphism", "frosted", "_template"):
            self.cli("create", key, success=False)
        self.assertEqual(path.read_text(), "# Frosted")
        self.cli("default", "unknown", success=False)
        (path.parent / "apple.json").write_text('{"shadowOpacity": 2}')
        self.cli("default", "frosted", success=False)
        self.assertEqual(self.cli("default"), "3d-glassmorphism")

    def test_apple_materials(self):
        self.cli("create", "paper-cut")
        self.cli("default", "paper-cut")
        art = self.root / "mark.svg"
        art.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        for key, glass in ((None, False), ("3d-glassmorphism", True)):
            preset = styles.material(styles.resolve(key))
            icon = self.root / f"{key}.icon"
            apple_icon.compose([art], preset["light"], preset["dark"], [("iOS", "iphoneos")], icon, preset)
            group = json.loads((icon / "icon.json").read_text())["groups"][0]
            self.assertIs(group["layers"][0]["glass"], glass)
            self.assertIs(group["specular"], glass)
            self.assertEqual(group["shadow"]["opacity"], 0.32 if glass else 0)
        self.assertEqual(styles.current(), "paper-cut")
