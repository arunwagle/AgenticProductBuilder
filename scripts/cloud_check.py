"""Exercise a synthetic, non-sensitive handoff between two independent runners."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

RUNNER = Path(__file__).resolve().parents[1] / "skills/agentic-product-builder/scripts/lifecycle.py"


def run(stage, checkpoint):
    with tempfile.TemporaryDirectory() as workspace:
        state = Path(workspace) / ".apb/state.json"

        def call(action, *args, message=""):
            return subprocess.run([sys.executable, str(RUNNER), action, workspace, *args],
                                  input=message, text=True, capture_output=True, check=True).stdout

        if stage == "pause":
            call("start", "--mode", "consultative")
            call("ask", message="Which synthetic notes should be included?")
            report = json.loads(call("pulse"))
            if report["next"] != "await_reply":
                raise RuntimeError("Expected a pending decision")
            shutil.copyfile(state, checkpoint)
            print("Synthetic consultation saved. The first runner can shut down.")
            return

        state.parent.mkdir()
        shutil.copyfile(checkpoint, state)
        report = json.loads(call("pulse"))
        if report["next"] != "await_reply" or "synthetic notes" not in call("resume"):
            raise RuntimeError("The saved consultation is missing")
        call("answer", "--decision", report["decision"], message="Only the sample folder.")
        assignments = json.loads(call("dispatch", "--step", "2"))
        task = assignments["Business Analyst"][0]
        if task["clarifications"][0]["answer"] != "Only the sample folder.":
            raise RuntimeError("Specialist did not receive the decision")
        if not task["instructions"] or json.loads(call("pulse"))["next"] != "continue":
            raise RuntimeError("Expected actionable resumed work")
        print("Fresh runner restored the decision and produced the Business Analyst assignment.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["pause", "resume"])
    args = parser.parse_args()
    run(args.stage, Path(os.environ["RUNNER_TEMP"]) / "synthetic-checkpoint.json")
