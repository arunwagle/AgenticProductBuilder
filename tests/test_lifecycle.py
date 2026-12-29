import json
import shutil
import runpy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/agentic-product-builder/scripts"
ENDS = [7, 13, 21, 28, 38, 45, 54, 60, 66, 73, 81, 86, 91, 95, 100]


class Lifecycle(unittest.TestCase):
    def call(self, action, *args, rows=None, code=0):
        proc = subprocess.run([sys.executable, str(self.scripts / "lifecycle.py"),
                               action, str(self.root), *args], capture_output=True,
                              input=rows if isinstance(rows, str) else json.dumps(rows), text=True)
        self.assertEqual(proc.returncode, code, (action, proc.stdout, proc.stderr))
        return proc.stdout + proc.stderr

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.state = self.root / ".apb/state.json"
        self.proof = self.root / "proof.md"
        self.proof.write_text("C1 example result")
        self.scripts = SCRIPTS
        self.call("start", "--mode", "mvp")
        self.assignments = {}

    def dispatch(self, *args):
        grouped = json.loads(self.call("dispatch", *args))
        self.assignments = {}
        for owner, tasks in grouped.items():
            for task in tasks:
                self.assertEqual(owner, task["owner"])
                self.assertTrue(task["role_prompt"] and task["instructions"])
                self.assertNotIn(task["step"], self.assignments)
                self.assignments[task["step"]] = task
        return grouped

    def row(self, n):
        task = self.assignments.get(n, {})
        row = dict(step=n, status="done", result=f"Observed case {n}", file="proof.md",
                   owner=task.get("owner"), assignment=task.get("assignment"),
                   mode="local", worker="director")
        if n == 18:
            row.update(integrations=[], no_integrations="Offline calculator")
        if n == 37:
            row.update(models=[dict(task="label notes", choice="light", evidence="fixture",
                                    options=dict(light=dict(fits=True, cost=1, reason="passes"),
                                                 large=dict(fits=True, cost=4, reason="passes")))])
        return row

    def test_resume_atomicity_and_recovery(self):
        self.call("start", "--mode", "mvp", code=1)
        self.call("record", rows=[self.row(1)], code=1)
        self.dispatch()
        initial = self.state.read_bytes()
        self.call("record", rows=[dict(self.row(1), owner="Developer")], code=1)
        self.call("record", rows=[dict(self.row(2), assignment=self.row(1)["assignment"])], code=1)
        self.call("record", rows=[self.row(1), self.row(8)], code=1)
        self.call("record", rows=[dict(self.row(1), status="na")], code=1)
        self.call("record", rows=[dict(self.row(1), file="../outside")], code=1)
        self.assertEqual(initial, self.state.read_bytes())
        self.call("record", rows=[self.row(1), dict(self.row(2), status="blocked", result="unknown")])
        self.assertIn("BLOCKED", self.call("resume"))
        self.call("gate", code=1)
        self.call("check", code=2)
        self.proof.write_text("updated")
        self.call("resume", code=1)
        self.call("record", rows=[self.row(1)], code=1)
        self.call("reopen", "--phase", "1", "--reason", "stale proof")
        self.dispatch()
        self.call("record", rows=[self.row(1)])
        self.assertIn("6 outstanding", self.call("resume"))

    def test_all_phases(self):
        begin = 1
        for phase, end in enumerate(ENDS, 1):
            self.call("brief", "--step", str(begin))
            self.dispatch()
            self.assertEqual(set(self.assignments), set(range(begin, end+1)))
            if phase == 10:
                self.assertIn("connector_policy", self.assignments[71])
                self.assertEqual(self.assignments[70]["model_routes"][0]["provider"], "OpenAI API")
            page = next((SCRIPTS.parents[2] / "docs/lifecycle").glob(f"{phase:02}-*.md")).read_text()
            for n, task in self.assignments.items():
                section = page.split(f"## Step {n} · ")[1].split("## Step ")[0]
                self.assertIn("**Owner** — " + task["owner"], section)
                self.assertEqual(task["instructions"], section.split("**Owner** — ")[1]
                                 .split("\n", 1)[1].split("**Evidence for review**")[0].strip())
                self.assertEqual(task["product_mode"], "mvp")
            rows = [self.row(i) for i in range(begin, end + 1)]
            if phase == 3:
                rows[18-begin]["integrations"] = [dict(
                    operation="read events", scope="read", evidence="fixture", choice="local",
                    hosts={h: dict(status="unknown", detail="offline")
                           for h in ["Codex", "Cursor", "Claude", "Databricks"]})]
                rows[18-begin].pop("no_integrations")
            if phase == 5:
                rows[34-begin]["uses"] = {"read events": "local"}
                route = rows[37-begin]["models"][0]
                route["choice"] = "large"
                self.assertIn("lowest cost", self.call("record", rows=rows, code=1))
                route["choice"] = "light"
                route["provider"] = "other"
                self.assertIn("constraint", self.call("record", rows=rows, code=1))
                del route["provider"]
                route["options"]["large"]["cost"] = None
                self.assertIn("unknown prices", self.call("record", rows=rows, code=1))
                route["options"]["large"]["cost"] = 4
            if phase in (5, 10):
                n = 34 if phase == 5 else 71
                self.assertEqual(self.assignments[n]["integrations"][0]["choice"], "local")
                rows[n-begin]["uses"] = {"read events": "custom"}
                self.call("record", rows=rows, code=1)
                rows[n-begin]["uses"] = {"read events": "local"}
            self.call("record", rows=rows)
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
        report = json.loads(self.call("pulse"))
        self.assertTrue(report["package_verified"])
        self.assertEqual(report["next"], "complete")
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

    def test_offline_and_drift(self):
        sync = runpy.run_path(str(SCRIPTS.parents[2] / "scripts/sync_guides.py"))
        self.assertEqual(sync["bundle"](), sync["OUTPUT"].read_text())
        copy = self.root / "standalone"
        shutil.copytree(SCRIPTS.parent, copy)
        self.scripts = copy / "scripts"
        first = self.dispatch()
        self.assertEqual(first, self.dispatch())
        old = self.row(1)
        guide = copy / "references/step-guide.md"
        content = guide.read_text()
        guide.write_text(content.replace("Write the request", "Explain the request"))
        self.call("record", rows=[old], code=1)
        self.assertNotEqual(first, self.dispatch())
        guide.write_text(content.replace("**Owner** — Product Director", "**Owner** — Developer", 1))
        self.call("dispatch", code=1)
        guide.unlink()
        self.call("dispatch", code=1)

    def test_consultation_and_connector_selection(self):
        self.root = self.root / "consult"
        self.root.mkdir()
        (self.root / "proof.md").write_text("test results")
        self.call("start", "--mode", "consultative")
        start = 1
        for p, end in enumerate(ENDS[:9], 1):
            self.dispatch()
            rows = [self.row(n) for n in range(start, end+1) if n in self.assignments]
            if p == 3:
                entry = dict(operation="read events", scope="read", evidence="synthetic probe",
                             choice="custom", hosts={h: dict(status="unknown", detail="no access")
                             for h in ["Codex", "Cursor", "Claude", "Databricks"]})
                rows[4] = dict(rows[4], integrations=[entry])
                self.call("record", rows=rows, code=1)
                entry["choice"] = "Claude"
                self.call("record", rows=rows, code=1)
                entry["hosts"]["Claude"] = dict(status="verified", cost=3, detail="test fixture")
                entry["hosts"]["Cursor"] = dict(status="verified", cost=1, detail="fixture")
                self.assertIn("lowest cost", self.call("record", rows=rows, code=1))
                entry["hosts"]["Claude"]["cost"] = 0
            if p == 5:
                rows[8]["models"][0].update(choice="large", advanced=True)
                rows[8]["models"][0]["options"]["light"].update(fits=False, reason="fails recall")
                rows[8]["models"][0]["justification"] = "Only large passes recall"
                self.call("record", rows=rows, code=1)
                rows[5]["uses"] = {"read events": "Claude"}
            self.call("record", rows=rows)
            if p in (6, 9):
                self.assertNotIn(end, self.assignments)
                self.call("dispatch", "--step", str(end), code=1)
                self.call("answer", rows="yes", code=1)
                self.call("ask", rows="Choose plan A or B?")
                self.assertIn("Choose plan", self.call("resume"))
                self.assertEqual(json.loads(self.call("pulse"))["next"], "await_reply")
                self.call("gate", code=1)
                self.call("answer", rows="  ", code=1)
                self.call("answer", rows="Plan A")
                self.dispatch()
                self.assertEqual(self.assignments[end]["decisions"][str(p)], "Plan A")
                self.call("record", rows=[self.row(end)])
            if p == 9:
                self.call("reopen", "--phase", "6", "--reason", "changed requirements")
                self.assertIn("awaits user input", self.call("resume"))
                break
            args = []
            if p == 6:
                (self.root / "review.json").write_text(json.dumps(dict(
                    phase=6, mode="self", verdict="pass", blockers=[], challenge="scale",
                    finding="local", resolution="bounded", residual_risk="capacity",
                    alternatives=["A", "B"], choice="A")))
                args = ["--review", "review.json"]
            self.call("gate", *args)
            start = end+1

    def test_legacy_and_replay(self):
        self.state.write_text(json.dumps(dict(version=1, phase=1, records={
            "1": dict(status="done", result="legacy discovery")}, gates={}, history=[])))
        self.assertIn("Revalidate legacy work", self.call("resume"))
        self.dispatch()
        result = dict(self.row(1), mode="delegated", worker="agent1")
        self.call("record", rows=[result])
        self.call("record", rows=[result], code=1)
        self.call("dispatch", "--step", "1", code=1)
        self.call("reopen", "--phase", "1", "--reason", "new scope")
        self.dispatch()
        self.call("record", rows=[result], code=1)
        self.call("resume", "--mode", "consultative", code=1)

    def test_questions_anywhere(self):
        self.call("ask", "--step", "1", rows="Audience?", code=1)
        self.root = self.root / "questions"
        self.root.mkdir()
        (self.root / "proof.md").write_text("case")
        self.call("start", "--mode", "consultative")
        self.dispatch()
        old = self.row(2)
        self.call("ask", "--step", "2", rows="Audience?")
        self.assertIn("Audience?", self.call("resume"))
        self.call("record", rows=[old], code=1)
        self.call("record", rows=[self.row(1)])
        self.dispatch()
        self.assertNotIn(2, self.assignments)
        self.call("answer", rows="Only me")
        self.call("record", rows=[old], code=1)
        self.dispatch()
        self.assertEqual(self.assignments[2]["clarifications"][0]["answer"], "Only me")
        self.call("ask", rows="Retention?")
        self.assertEqual(self.dispatch(), {})
        self.call("answer", rows="One day")
        self.dispatch()
        self.assertEqual(len(self.assignments[3]["clarifications"]), 2)
        self.call("reopen", "--phase", "1", "--reason", "scope")
        self.dispatch()
        self.assertEqual(self.assignments[3]["clarifications"], [])

    def test_mode_required_and_private_alerts(self):
        self.root = self.root / "away"
        self.root.mkdir()
        self.assertIn("MVP or consultative?", self.call("start", code=1))
        self.assertFalse((self.root / ".apb").exists())
        self.call("start", "--mode", "consultative")
        self.call("ask", "--step", "2", rows="confidential details")
        report = json.loads(self.call("pulse"))
        self.assertEqual(report["next"], "continue")
        self.assertNotIn("2", report["ready"])
        self.assertNotIn("confidential", str(report))
        token = report["decision"]
        args = ["--decision", token]
        notice = self.call("reserve", *args, "--channel", "slack")
        self.assertNotIn("confidential", notice)
        self.call("reserve", *args, "--channel", "whatsapp", code=1)
        self.assertEqual(json.loads(self.call("pulse"))["alert"], "reserved")
        self.call("resolve", *args, "--outcome", "sent")
        self.call("answer", rows="stale", code=1)
        self.call("answer", *args, rows="yes")
        self.call("ask", rows="Second question")
        self.call("answer", *args, rows="stale", code=1)
        report = json.loads(self.call("pulse"))
        self.assertEqual(report["next"], "await_reply")
        self.call("reserve", "--decision", report["decision"], "--channel", "whatsapp")
        self.call("resolve", "--decision", report["decision"], "--outcome", "unknown")
        self.call("reserve", "--decision", report["decision"], "--channel", "whatsapp", code=1)
