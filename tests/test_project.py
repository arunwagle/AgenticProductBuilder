import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "skills/agentic-product-builder/scripts/project.py"


class DeliveryTests(unittest.TestCase):
    def invoke(self, action, expected):
        result = subprocess.run([sys.executable, str(CLI), action, str(self.root)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr + result.stdout)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "demo"
        self.invoke("init", 0)
        self.ledger = self.root / "docs/delivery.json"
        self.row = dict(id="C1", needs=[], covers=["R1"], tests=["test.py"],
                        status="verified", proof="docs/verification.md")
        self.data = dict(requirements=["R1"], slices=[self.row])
        (self.root / "test.py").write_text("assert 2 + 2 == 4")
        (self.root / self.row["proof"]).write_text("C1 and C2 passed")

    def check(self, code):
        self.ledger.write_text(json.dumps(self.data))
        self.invoke("check", code)

    def test_non_overwrite(self):
        self.check(0)
        self.invoke("init", 1)
        self.invoke("check", 0)

    def test_coverage(self):
        self.invoke("check", 1)
        self.data["requirements"].append("R2")
        self.check(1)
        self.row["covers"].append("R2")
        self.check(0)

    def test_dependencies(self):
        self.data["slices"].append(dict(self.row, id="C2", needs=["C1"]))
        self.check(0)
        self.row["status"] = "blocked"
        self.check(1)
        self.data["slices"][1]["status"] = "planned"
        self.check(2)
        self.row["needs"] = ["C2"]
        self.check(1)

    def test_evidence(self):
        (self.root / self.row["proof"]).write_text("C10 passed")
        self.check(1)
        self.row["proof"] = "missing"
        self.check(1)

    def test_escape(self):
        outside = self.root.parent / "private"
        outside.write_text("C1")
        (self.root / "link").symlink_to(outside)
        for path in ("link", "../private", str(outside), "absent"):
            self.row["tests"] = [path]
            self.check(1)
