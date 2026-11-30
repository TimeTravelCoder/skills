import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PortabilityTests(unittest.TestCase):
    def test_description_fits_all_documented_clients(self):
        entry = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        metadata = entry.split("---", 2)[1]
        fields = re.search(r"^description: >-\n((?:  [^\n]+\n)+)", metadata, re.M)
        description = " ".join(line.strip() for line in fields[1].splitlines())
        self.assertLessEqual(len(description), 200, description)
        self.assertIn("中文数字电路导师", description)
        self.assertIn("digital electronics tutoring", description)

    def test_chat_exports_can_be_read_in_isolation(self):
        portable = ROOT / "portable"
        full = (portable / "TUTOR-PROMPT.md").read_text(encoding="utf-8")
        brief = (portable / "PROMPT-LITE.txt").read_text(encoding="utf-8")
        knowledge = (portable / "KNOWLEDGE.md").read_text(encoding="utf-8")
        for content in (full, brief, knowledge):
            self.assertNotIn("](", content, "chat text should not rely on relative links")
        self.assertLessEqual(len(brief.strip()), 1500)
        alias = (ROOT / "gemini/gem-instructions.md").read_text(encoding="utf-8")
        self.assertEqual(full, alias)

    def test_hdl_launcher_reports_missing_tools(self):
        result = subprocess.run([sys.executable, str(ROOT / "examples/hdl/run.py")],
                                env={**os.environ, "PATH": ""}, cwd=ROOT,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 127)
        self.assertIn("iverilog", result.stderr)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
