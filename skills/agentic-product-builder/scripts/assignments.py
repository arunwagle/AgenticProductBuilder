"""Read the offline guide and issue role-specific work for the active phase."""
import hashlib
import json
import re
import uuid

from project import require
from integrations import POLICY
from selection import POLICY as SELECTION


def load_briefs(ref, roles, phases, steps):
    text = (ref / "step-guide.md").read_text()
    briefs = {}
    sections = re.split(r"(?m)^# Phase ", text)[1:]
    require(len(sections) == len(phases), "Missing or duplicate phase guide")
    for p, section in enumerate(sections, 1):
        intro, *entries = re.split(r"(?m)^## Step ", section)
        title, objective = intro.split("\n", 1)
        require(title == f"{p} · {phases[p]}" and objective.strip(), f"Invalid guide phase {p}")
        for entry in entries:
            heading, body = entry.strip().split("\n", 1)
            n, action = heading.split(" · ", 1)
            require(n == str(len(briefs) + 1) and n in steps, f"Unexpected guide step {n}")
            phase, owner, task, criterion = steps[n]
            owner_line, rest = body.strip().split("\n", 1)
            instructions, sep, proof = rest.partition("**Evidence for review** — ")
            require(phase == p and action == task and owner_line == f"**Owner** — {owner}"
                    and instructions.strip() and sep and proof.strip() == criterion.rstrip(".") + ".",
                    f"Guide does not match catalog at step {n}")
            briefs[n] = dict(step=int(n), phase=p, objective=objective.strip(), owner=owner,
                             role_prompt=roles[owner].strip(), action=task, connector_policy=POLICY,
                             instructions=instructions.strip(), acceptance=criterion)
    require(briefs.keys() == steps.keys(), "Incomplete step guide")
    return briefs


def fingerprint(brief):
    return hashlib.sha256(json.dumps(brief, sort_keys=True).encode()).hexdigest()


def dispatch(state, briefs, pending, step):
    numbers = pending if step is None else [str(step)]
    groups = {}
    for n in numbers:
        brief = briefs[n]
        require(n in pending and brief["phase"] == state["phase"], "Select an unfinished active step")
        issued = state["assignments"].get(n)
        digest = fingerprint(brief)
        if not issued or issued["digest"] != digest:
            issued = dict(assignment=uuid.uuid4().hex, digest=digest, owner=brief["owner"])
            state["assignments"][n] = issued
        groups.setdefault(brief["owner"], []).append(dict(
            brief, assignment=issued["assignment"], product_mode=state["product_mode"],
            selection_policy=SELECTION,
            model_routes=state["records"].get("37", {}).get("models", []),
            mode_instructions=("Make reversible assumptions. Do not request user input. "
                               "Use a safe local fallback for unavailable external dependencies."
                               if state["product_mode"] == "mvp" else
                               "Ask through the director whenever user input is needed at any step. "
                               "Honor recorded decisions and do not invent answers."),
            integrations=state["records"].get("18", {}).get("integrations", []),
            clarifications=[item for item in state.get("clarifications", []) if "answer" in item],
            decisions={k: v["answer"] for k, v in state["consultations"].items() if "answer" in v}))
    return groups


def result_identity(state, n, row, brief):
    issued = state["assignments"].get(n)
    require(issued and issued["digest"] == fingerprint(brief),
            f"Run dispatch for the current guide before recording step {n}")
    require(row.get("owner") == issued["owner"] == brief["owner"]
            and row.get("assignment") == issued["assignment"], f"Assignment mismatch at step {n}")
    mode, worker = row.get("mode"), row.get("worker")
    require(mode in ("delegated", "local") and isinstance(worker, str) and worker.strip(),
            f"Supply execution mode and worker for step {n}")
    return dict(issued, mode=mode, worker=worker.strip())


def upgrade(state, steps):
    """Preserve closed v1 results without claiming a historical dispatch."""
    if state["version"] == 1:
        state["assignments"] = {}
        state["product_mode"] = "mvp"
        state["consultations"] = {}
        for n, record in state["records"].items():
            if steps[n][0] < state["phase"]:
                record["mode"] = "legacy"
            else:
                record.update(status="blocked", result="Revalidate legacy work: " + record["result"])
        state["version"] = 2
