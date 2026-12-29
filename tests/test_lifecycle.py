import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/agentic-product-builder/scripts"
ENDS = [7, 13, 21, 28, 38, 45, 54, 60, 66, 73, 81, 86, 91, 95, 100]


class Lifecycle(unittest.TestCase):
    def call(self, action, *args, rows=None, code=0):
        proc = subprocess.run([sys.executable, str(SCRIPTS / "lifecycle.py"),
                               action, str(self.root), *args], capture_output=True,
                              input=json.dumps(rows), text=True)
        self.assertEqual(proc.returncode, code, (action, proc.stdout, proc.stderr))
        return proc.stdout + proc.stderr

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.state = self.root / ".apb/state.json"
        self.proof = self.root / "proof.md"
        self.proof.write_text("C1 example result")
        self.call("start")

    def row(self, n):
        return dict(step=n, status="done", result=f"Observed case {n}", file="proof.md")

    def test_resume_atomicity_and_recovery(self):
        self.call("start", code=1)
        initial = self.state.read_bytes()
        self.call("record", rows=[self.row(1), self.row(8)], code=1)
        self.call("record", rows=[dict(self.row(1), status="na")], code=1)
        self.call("record", rows=[dict(self.row(1), file="../outside")], code=1)
        self.assertEqual(initial, self.state.read_bytes())
        self.call("record", rows=[self.row(1), dict(step=2, status="blocked", result="unknown")])
        self.assertIn("BLOCKED", self.call("resume"))
        self.call("gate", code=1)
        self.call("check", code=2)
        self.proof.write_text("updated")
        self.call("resume", code=1)
        self.call("record", rows=[self.row(1)])
        self.assertIn("6 outstanding", self.call("resume"))

    def test_all_phases(self):
        begin = 1
        for phase, end in enumerate(ENDS, 1):
            self.call("brief", "--step", str(begin))
            self.call("record", rows=[self.row(i) for i in range(begin, end + 1)])
            begin = end + 1
            args = []
            if phase in (6, 10, 12, 13):
                path = self.root / f"review{phase}.json"
                args = ["--review", path.name]
                review = dict(phase=phase, mode="self", verdict="pass", blockers=["defect"],
                              challenge="replay", finding="duplicate", resolution="deduplicate",
                              residual_risk="timeout", alternatives=["a", "b"], choice="b")
                path.write_text(json.dumps(review))
                self.assertIn("blockers", self.call("gate", *args, code=1))
                review["blockers"] = []
                path.write_text(json.dumps(review))
            if phase == 9:
                self.call("gate", code=1)
                (self.root / "docs").mkdir()
                ledger = self.root / "docs/delivery.json"
                item = dict(id="C1", status="planned", tests=["test.py"], covers=["R1"],
                            needs=[], proof="proof.md")
                data = dict(requirements=["R1"], slices=[item])
                ledger.write_text(json.dumps(data))
            if phase == 10:
                self.assertIn("incomplete", self.call("gate", *args, code=1))
                item["status"] = "verified"
                ledger.write_text(json.dumps(data))
                (self.root / "test.py").write_text("assert 1 + 1 == 2")
            if phase in (10, 11, 13):
                before = self.state.read_bytes()
                self.call("gate", *args, "--run", sys.executable, "-c", "exit(3)", code=1)
                self.assertEqual(before, self.state.read_bytes())
                args += ["--run", sys.executable, "test.py"]
            self.call("gate", *args)
        self.call("check")
        state = json.loads(self.state.read_text())
        self.assertEqual(len(state["records"]), 100)
        self.assertEqual(len(state["gates"]), 15)
        ledger.write_text(ledger.read_text() + "\n")
        self.assertIn("phase 10", self.call("check", code=1))
        self.call("reopen", "--phase", "3", "--reason", "next release")
        self.assertIn("Phase 3.", self.call("resume"))
        state = json.loads(self.state.read_text())
        self.assertEqual(len(state["records"]), 13)
        self.assertEqual(len(state["history"][0]["records"]), 87)
