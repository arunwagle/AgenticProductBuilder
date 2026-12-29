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

from project import check, require

REF = Path(__file__).resolve().parents[1] / "references"
REVIEW = {6, 10, 12, 13}
RUN = {10, 11, 13}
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


def validate(root, state, steps):
    phase = state["phase"]
    require(state["version"] == 1 and 1 <= phase <= 16 and
            set(state["gates"]) == {str(i) for i in range(1, phase)}, "Invalid checkpoint")
    stale = []
    for number, (p, *_) in steps.items():
        record = state["records"].get(number)
        require(record is None or p <= phase, "Unexpected future record")
        if p < phase:
            require(record and record["status"] in ("done", "na"), "Incomplete prior phase")
        if record and record["status"] != "blocked":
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
        require(check(root, "docs/delivery.json") == 0, "Reassess delivery and reopen phase 10")
        if delivery_snapshot(root) != state["gates"]["10"]["ledger"]:
            stale.append(10)
    if stale:
        raise ValueError(f"Evidence changed. Reassess and reopen phase {min(stale)}")


def document(root, row):
    path = row["file"]
    return {"file": path, "sha256": evidence(root, path)}


def note(value):
    require(isinstance(value, str) and value.strip(), "Supply a decision or explanation")
    return value.strip()


def record(root, state, steps, rows):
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
        if status != "blocked":
            item.update(document(root, row))
        state["records"][n] = item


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
    state["gates"][str(p)] = result
    state["phase"] += 1


def reopen(state, steps, phase, reason):
    require(1 <= phase <= min(state["phase"], 15), "Invalid restart phase")
    state["history"].append(dict(phase=phase, reason=note(reason),
                                 records={n: v for n, v in state["records"].items()
                                          if steps[n][0] >= phase},
                                 gates={n: v for n, v in state["gates"].items() if int(n) >= phase}))
    state["phase"] = phase
    state["records"] = {n: v for n, v in state["records"].items() if steps[n][0] < phase}
    state["gates"] = {n: v for n, v in state["gates"].items() if int(n) < phase}


def execute(args, path):
    roles, phases, steps = catalog()
    root, action = args.root, args.action
    if action == "start":
        require(not path.exists(), "Checkpoint exists. Use resume")
        state = dict(version=1, phase=1, records={}, gates={}, history=[])
        save(path, state)
    else:
        state = json.loads(path.read_text())
    if action == "reopen":
        reopen(state, steps, args.phase, args.reason)
    if action == "record":
        record(root, state, steps, json.load(sys.stdin))
    validate(root, state, steps)
    p = state["phase"]
    pending = [n for n, spec in steps.items() if spec[0] == p and
               state["records"].get(n, {}).get("status") not in ("done", "na")]
    if action == "gate":
        require(p <= 15 and not pending, f"No open gate or unfinished steps {pending}")
        gate(root, state, args)
        validate(root, state, steps)
    if action in ("reopen", "gate", "record"):
        save(path, state)
    if action == "brief":
        phase, owner, task, proof = steps[str(args.step)]
        require(phase == p, "Select an active step")
        print(owner, roles[owner].strip(), task, "Acceptance: " + proof, sep="\n")
        return 0
    if action == "gate":
        print(f"Passed phase {p}")
        return 0
    if p == 16:
        print("All 15 gates closed. Inspect exclusions and scope before claiming release.")
        return 0
    print(f"Phase {p}. {phases[p]} — {len(pending)} outstanding")
    for n in pending:
        entry = state["records"].get(n)
        print(n, *steps[n][1:], *(["BLOCKED", entry["result"]] if entry else []), sep=" | ")
    if not pending:
        print("Ready for gate", "--review" if p in REVIEW else "", "--run" if p in RUN else "")
    return 2 if action == "check" else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices="start resume brief record gate reopen check".split())
    parser.add_argument("root", type=Path)
    parser.add_argument("--step", type=int)
    parser.add_argument("--phase", type=int)
    parser.add_argument("--reason")
    parser.add_argument("--review")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--run", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        args.root = args.root.resolve(strict=True)
        with locked(args.root) as path:
            return execute(args, path)
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Lifecycle error — {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
