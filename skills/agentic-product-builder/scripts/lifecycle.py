"""Checkpoint and qualify a product lifecycle. Python 3.9+, macOS or Linux."""
import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import uuid

from project import check, require
from selection import model_routes
from integrations import check_inventory, check_usage
from assignments import dispatch, fingerprint, load_briefs, result_identity, upgrade

REF = Path(__file__).resolve().parents[1] / "references"
REVIEW = {6, 10, 12, 13}
RUN = {10, 11, 13}
CONSULT = {6: "45", 9: "66"}
MODES = ("mvp", "consultative")
ENDS = [7, 13, 21, 28, 38, 45, 54, 60, 66, 73, 81, 86, 91, 95, 100]


def catalog():
    # Keep the prompt in a separate section for each role.
    roles = dict(re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)",
                            (REF / "specialists.md").read_text(), re.M | re.S))
    phases, steps = {}, {}
    for line in (REF / "lifecycle.md").read_text().splitlines():
        title = re.match(r"^## (\d+)\. (.+)", line)
        if title:
            phase = int(title[1])
            require(phase == len(phases) + 1, "Phase order")
            phases[phase] = title[2]
        if re.match(r"^\| *\d+ *\|", line):
            number, owner, task, criterion = [s.strip() for s in line.strip("|").split("|")]
            require(int(number) == len(steps) + 1 and int(number) <= ENDS[phase - 1]
                    and owner in roles and roles[owner].strip() and task and criterion,
                    f"Invalid catalog step {number}")
            steps[number] = (phase, owner, task, criterion)
    require(len(roles) == len(phases) == 15 and len(steps) == 100
            and all(steps[str(n)][0] == i for i, n in enumerate(ENDS, 1)), "Incomplete catalog")
    return roles, phases, steps


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence(root, path):
    require(isinstance(path, str) and path and not Path(path).is_absolute(), "Use relative proof")
    target = (root / path).resolve()
    require(root in target.parents and target.relative_to(root).parts[0] not in (".apb", ".git")
            and target.is_file() and target.stat().st_size and target.read_bytes().strip(),
            f"Missing, empty or external evidence {path}")
    return digest(target)


def save(path, state):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        json.dump(state, tmp, indent=2, sort_keys=True)
        tmp.write("\n")
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, path)


@contextmanager
def locked(root):
    folder = root / ".apb"
    require(not folder.is_symlink(), "Unsafe state directory")
    folder.mkdir(exist_ok=True)
    with open(folder / ".lock", "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path = folder / "state.json"
        require(not path.is_symlink(), "Unsafe state file")
        yield path


def delivery_snapshot(root):
    ledger = "docs/delivery.json"
    data = json.loads((root / ledger).read_text())
    paths = {ledger}
    for item in data["slices"]:
        paths.update(item["tests"])
        paths.add(item["proof"])
    return {name: evidence(root, name) for name in sorted(paths)}


def validate(root, state, steps, briefs):
    phase = state["phase"]
    require(state["version"] == 2 and 1 <= phase <= 16 and
            set(state["gates"]) == {str(i) for i in range(1, phase)}, "Invalid checkpoint")
    if state["product_mode"] == "consultative":
        for prior in CONSULT:
            if prior < phase:
                require(state["consultations"].get(str(prior), {}).get("answer"),
                        f"Missing user decision for phase {prior}")
    stale = []
    for number, (p, *_) in steps.items():
        record = state["records"].get(number)
        require(record is None or p <= phase, "Unexpected future record")
        if p < phase:
            require(record and record["status"] in ("done", "na"), "Incomplete prior phase")
        if record and record["status"] != "blocked":
            if record.get("mode") != "legacy":
                if record.get("digest") != fingerprint(briefs[number]) or record.get("owner") != steps[number][1]:
                    stale.append(p)
            try:
                if evidence(root, record["file"]) != record["sha256"]:
                    stale.append(p)
            except (ValueError, OSError):
                stale.append(p)
    for key, gate in state["gates"].items():
        p = int(key)
        require(p not in RUN or gate["exit"] == 0, "Missing successful run")
        require(p not in REVIEW or gate["review"]["verdict"] == "pass", "Missing review")
        if p in REVIEW:
            review = gate["review"]
            try:
                if evidence(root, review["file"]) != review["sha256"]:
                    stale.append(p)
            except (ValueError, OSError):
                stale.append(p)
    if phase > 10:
        require(check(root, "docs/delivery.json", quiet=True) == 0, "Reassess delivery and reopen phase 10")
        if delivery_snapshot(root) != state["gates"]["10"]["ledger"]:
            stale.append(10)
    if stale:
        raise ValueError(f"Evidence or assignment changed. Reassess and reopen phase {min(stale)}")


def document(root, row):
    path = row["file"]
    return {"file": path, "sha256": evidence(root, path)}


def note(value):
    require(isinstance(value, str) and value.strip(), "Supply a decision or explanation")
    return value.strip()


def record(root, state, steps, briefs, rows):
    require(isinstance(rows, list) and rows, "Expected a nonempty JSON array")
    seen = set()
    for row in rows:
        n = str(row["step"])
        require(n not in seen and steps[n][0] == state["phase"], f"Duplicate or inactive step {n}")
        seen.add(n)
        status = row["status"]
        require(status in ("done", "na", "blocked"), "Unknown step status")
        require(status != "na" or int(n) in {9, 34, 37, 57, 58, 59, 69, 70, 71, 78, 80,
                                              88, 92, 93, 94, 95, 96, 99, 100},
                f"Required step {n} cannot be excluded")
        item = {"status": status, "result": note(row["result"])}
        item.update(result_identity(state, n, row, briefs[n]))
        if status != "blocked":
            item.update(document(root, row))
            if n == "37":
                item["models"] = model_routes(row, state["product_mode"])
            if n == "18":
                item.update(check_inventory(row))
            if n in ("34", "71"):
                inventory = state["records"]["18"].get("integrations")
                require(inventory is not None, "Reopen phase 3 for legacy connector discovery")
                item.update(check_usage(row, inventory))
        state["records"][n] = item
        del state["assignments"][n]


def waiting(state):
    phase = state["phase"]
    if state["product_mode"] == "consultative" and phase in CONSULT:
        if not state["consultations"].get(str(phase), {}).get("answer"):
            return CONSULT[phase]
    return None


def open_question(state):
    return next((q for q in state["clarifications"] if "answer" not in q), None)


def current_decision(state):
    question = open_question(state)
    if question:
        return question
    checkpoint = state["consultations"].get(str(state["phase"]), {})
    if checkpoint.get("question") and not checkpoint.get("answer"):
        return checkpoint
    return None


def pulse(state, pending):
    """Return minimal scheduler context without exposing user text or product data."""
    phase = state["phase"]
    decision = current_decision(state)
    ready = [n for n in pending if n != waiting(state)
             and (not decision or (decision.get("step") and decision["step"] != n))
             and state["records"].get(n, {}).get("status") != "blocked"]
    if phase == 16:
        action = "complete"
    elif ready:
        action = "continue"
    elif decision:
        action = "await_reply"
    elif pending and pending == [waiting(state)]:
        action = "ask"
    elif pending:
        action = "blocked"
    else:
        action = "gate"
    report = dict(phase=phase, mode=state["product_mode"], next=action, ready=ready,
                  package_verified=phase > 13)
    if decision:
        report.update(decision=decision["id"], alert=decision.get("alert", {}).get("status", "pending"))
    return report


def alert(state, args):
    decision = current_decision(state)
    require(decision and args.decision == decision["id"], "No matching open decision")
    if args.action == "reserve":
        require(args.channel and "alert" not in decision, "Specify a channel or reconcile the prior alert")
        decision["alert"] = dict(channel=args.channel, status="reserved")
        return {"decision": args.decision, "channel": args.channel,
                "message": f"Agentic Product Builder needs your input. Open the original Codex chat "
                           f"to review decision {args.decision}."}
    notification = decision.get("alert", {})
    require(notification.get("status") == "reserved" and args.outcome,
            "Resolve a reserved alert with an explicit outcome")
    notification["status"] = args.outcome
    return notification


def consult(state, action, pending, step):
    require(state["product_mode"] == "consultative" and state["phase"] <= 15,
            "Questions require an active consultative project")
    last = waiting(state)
    question = open_question(state)
    key = str(state["phase"])
    checkpoint = state["consultations"].get(key, {})
    if question:
        require(action == "answer" and (step is None or str(step) == question["step"]),
                "Answer the pending clarification first")
        question["answer"] = note(sys.stdin.read())
        # A decision changes the context of all unfinished work.
        state["assignments"].clear()
        return
    if action == "ask" and (step is not None or not last or pending != [last]):
        require(not checkpoint or checkpoint.get("answer"), "Answer the checkpoint first")
        target = str(step) if step is not None else None
        require(target is None or target in pending, "Choose an unfinished step")
        state["clarifications"].append(dict(phase=state["phase"], step=target,
                                            question=note(sys.stdin.read())))
        return
    require(last and pending == [last], "Complete the proposal steps before consultation")
    thread = state["consultations"].setdefault(key, {})
    if action == "ask":
        require(not thread, "Question already saved. Resume to retrieve it")
        thread["question"] = note(sys.stdin.read())
    else:
        require(thread.get("question"), "Save the question before recording the user reply")
        thread["answer"] = note(sys.stdin.read())


def gate(root, state, args):
    p = state["phase"]
    result = {}
    if p in REVIEW:
        require(args.review, "Supply --review with a critic report")
        report = document(root, {"file": args.review})
        data = json.loads((root / args.review).read_text())
        require(data["phase"] == p and data["mode"] in ("independent", "self")
                and data["verdict"] == "pass" and data["blockers"] == [],
                "Critique must pass with no open blockers")
        for field in ("challenge", "finding", "resolution", "residual_risk"):
            note(data[field])
        if p == 6:
            options = data["alternatives"]
            require(isinstance(options, list) and len({note(x) for x in options}) >= 2
                    and data["choice"] in options, "Compare candidates and select one")
        result["review"] = dict(report, verdict="pass", mode=data["mode"])
    if p in (9, 10):
        code = check(root, "docs/delivery.json")
        require(p == 9 or code == 0, "Delivery is incomplete")
    if p == 10:
        result["ledger"] = delivery_snapshot(root)
    if p in RUN:
        require(args.run, "Supply --run COMMAND ... as the last argument")
        run = subprocess.run(args.run, cwd=root, timeout=args.timeout, stdin=subprocess.DEVNULL)
        require(run.returncode == 0, f"Check failed with exit {run.returncode}")
        result.update(exit=0, command=args.run)
    state["assignments"] = {}
    state["gates"][str(p)] = result
    state["phase"] += 1


def reopen(state, steps, phase, reason):
    require(1 <= phase <= min(state["phase"], 15), "Invalid restart phase")
    state["history"].append(dict(phase=phase, reason=note(reason),
                                 clarifications=[q for q in state["clarifications"] if q["phase"] >= phase],
                                 consultations={k: v for k, v in state["consultations"].items()
                                                if int(k) >= phase},
                                 records={n: v for n, v in state["records"].items()
                                          if steps[n][0] >= phase},
                                 gates={n: v for n, v in state["gates"].items() if int(n) >= phase}))
    state["clarifications"] = [q for q in state["clarifications"] if q["phase"] < phase]
    state["consultations"] = {k: v for k, v in state["consultations"].items() if int(k) < phase}
    state["assignments"] = {}
    state["phase"] = phase
    state["records"] = {n: v for n, v in state["records"].items() if steps[n][0] < phase}
    state["gates"] = {n: v for n, v in state["gates"].items() if int(n) < phase}


def execute(args, path):
    roles, phases, steps = catalog()
    briefs = load_briefs(REF, roles, phases, steps)
    root, action = args.root, args.action
    require(not args.mode or action == "start", "Mode is saved at start. Resume uses the saved mode")
    if action == "start":
        require(not path.exists(), "Checkpoint exists. Use resume")
        state = dict(version=2, assignments={}, product_mode=args.mode,
                     clarifications=[], consultations={}, phase=1, records={}, gates={}, history=[])
        save(path, state)
    else:
        state = json.loads(path.read_text())
        upgrade(state, steps)
        state.setdefault("clarifications", [])
    require(state["product_mode"] in MODES, "Invalid product mode")
    if action == "reopen":
        reopen(state, steps, args.phase, args.reason)
    question = open_question(state)
    if action == "record":
        rows = json.load(sys.stdin)
        if question:
            require(question["step"] and all(str(row["step"]) != question["step"] for row in rows),
                    "Resolve the clarification before recording dependent work")
        if waiting(state):
            require(all(str(row["step"]) != waiting(state) for row in rows),
                    "Await the user reply before finalizing")
        record(root, state, steps, briefs, rows)
    validate(root, state, steps, briefs)
    p = state["phase"]
    pending = [n for n, spec in steps.items() if spec[0] == p and
               state["records"].get(n, {}).get("status") not in ("done", "na")]
    decision = current_decision(state)
    if decision and "id" not in decision:
        decision["id"] = uuid.uuid4().hex[:16]
        save(path, state)
    if action == "pulse":
        print(json.dumps(pulse(state, pending)))
        return 0
    if action in ("reserve", "resolve"):
        result = alert(state, args)
        save(path, state)
        print(json.dumps(result))
        return 0
    if action in ("ask", "answer"):
        if action == "answer" and (args.decision or (decision and "alert" in decision)):
            require(decision and args.decision == decision["id"], "Reply does not match the open decision")
        consult(state, action, pending, args.step)
        if action == "ask":
            current_decision(state)["id"] = uuid.uuid4().hex[:16]
        question = open_question(state)
        save(path, state)
    if action == "dispatch":
        hold = waiting(state)
        require(not hold or str(args.step) != hold, "Await the user reply before finalizing")
        ready = [n for n in pending if n != hold and
                 (not question or (question["step"] and question["step"] != n))]
        groups = dispatch(state, briefs, ready, args.step)
        save(path, state)
        print(json.dumps(groups, indent=2, ensure_ascii=False))
        return 0
    if action == "gate":
        require(not question and not waiting(state) and p <= 15 and not pending, f"No open gate or unfinished steps {pending}")
        gate(root, state, args)
        validate(root, state, steps, briefs)
    if action in ("reopen", "gate", "record"):
        save(path, state)
    if action == "brief":
        phase, owner, task, proof = steps[str(args.step)]
        require(phase == p, "Select an active step")
        print(json.dumps(briefs[str(args.step)], indent=2, ensure_ascii=False))
        return 0
    if action == "gate":
        print(f"Passed phase {p}")
        return 0
    print("Product mode:", state["product_mode"])
    if current_decision(state):
        print("Decision", current_decision(state)["id"])
    if question:
        print("Awaiting clarification for", question["step"] or "phase", question["question"])
    if waiting(state):
        question = state["consultations"].get(str(p), {}).get("question")
        print(f"Step {waiting(state)} awaits user input.", question or "Prepare the proposal first.")
    legacy = [n for n, row in state["records"].items() if row.get("mode") == "legacy"]
    if legacy:
        print(f"{len(legacy)} legacy results predate detailed assignments. Reopen to requalify.")
    if p == 16:
        print("All 15 gates closed. Inspect exclusions and scope before claiming release.")
        return 0
    print(f"Phase {p}. {phases[p]} — {len(pending)} outstanding")
    for n in pending:
        entry = state["records"].get(n)
        print(n, *steps[n][1:], *(["BLOCKED", entry["result"]] if entry else []), sep=" | ")
    if not pending and not open_question(state):
        print("Ready for gate", "--review" if p in REVIEW else "", "--run" if p in RUN else "")
    return 2 if action == "check" else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices="start resume pulse reserve resolve brief dispatch ask answer record gate reopen check".split())
    parser.add_argument("root", type=Path)
    parser.add_argument("--mode", choices=MODES)
    parser.add_argument("--decision")
    parser.add_argument("--channel", choices=("slack", "whatsapp"))
    parser.add_argument("--outcome", choices=("sent", "failed", "unknown"))
    parser.add_argument("--step", type=int)
    parser.add_argument("--phase", type=int)
    parser.add_argument("--reason")
    parser.add_argument("--review")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--run", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        if args.action == "start":
            require(args.mode, "MVP or consultative?")
        args.root = args.root.resolve(strict=True)
        with locked(args.root) as path:
            return execute(args, path)
    except (AttributeError, OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Lifecycle error — {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
