# Operator guide

Set `L` to the absolute path of this skill's scripts/lifecycle.py and run from the product root. Python 3.9+, macOS or Linux. One coordinating agent writes state. The runner serializes writers and atomically replaces .apb/state.json. Ignore .apb/.lock in Git. Keep sanitized checkpoints and proof together across sessions. Never store credentials or personal inputs in records or command arguments.

## Start, dispatch, resume

For a new build without a specified mode, ask only “MVP or consultative?” before initialization. The following example assumes the user selected MVP. Use [background work and mobile decisions](away.md) for scheduled continuation and alerts.

```sh
python3 "$L" start . --mode mvp
python3 "$L" resume .
python3 "$L" dispatch .
```

Start once, including for existing repositories. Import existing work by checking it against the catalog in order. Preserve the existing delivery ledger. On later sessions use resume, inspect .apb/state.json for completed results and blocked reasons, review Git changes and verify the latest working example before continuing. A checkpoint is not authority to repeat a side effect. Inspect the destination before retrying an interrupted push, migration, purchase or release.

For consultative builds substitute `--mode consultative` at start. A new project requires an explicit choice. Resume never changes modes. Older version 1 checkpoints default to MVP, label closed records as legacy and require revalidation of active work. Reopen phase 3 if legacy integration evidence is missing.

### Assign work

Dispatch prints JSON grouped by owner. It issues one ID per step, reusable across sessions until recorded or reopened. Use `dispatch . --step 2` for one eligible step. `brief . --step 2` only previews the instructions. When the host supports delegation, the director sends each full assignment to the named specialist with input context, allowed paths, limits and relevant previous results. Track the host worker identity. Group tasks by role but sequence dependent work. Return step, assignment, owner, result, status, evidence path and the step 18 [connector inventory](connectors.md) and step 37 [model choices](selection.md) where applicable. The director checks the actual response source and supplies worker and mode. Use local for director-owned work or disclosed single-agent fallback. The runner validates reported identity fields and guide consistency. It cannot launch agents or authenticate the worker on its own.

### Consultative checkpoints

In consultative mode ask whenever a decision needs the user, from discovery through operations. For a targeted question use `python3 "$L" ask . --step 2` with the question on stdin. The runner holds that unfinished step and allows independent work. Without --step, a question holds the phase or serves as the scheduled checkpoint when due. Ask in chat, record the real reply with `answer`, then dispatch unfinished tasks again with the updated context. Resolve one question or related batch at a time. Reopening a phase archives its questions and answers. MVP never pauses for product input.

After steps 39–44, present the design options, recommendation and tradeoffs. After steps 61–65, present the proposed implementation scope, ordering, integrations, costs and release targets. In each case persist the sanitized question with `python3 "$L" ask .` using plain text on stdin and actually ask it in chat. Resume shows the saved question. Wait for a substantive user decision. Never infer acceptance from silence. Record the user's sanitized decision with `python3 "$L" answer .` on stdin. Reconcile changes and dispatch again. Steps 45 and 66 are respectively withheld until the corresponding reply. Reopen affected phases for material changes, which clears their decisions. MVP runs skip both consultations.

## Save progress after each meaningful result

Keep immutable snapshots such as docs/evidence/v1/01.md alongside evolving product docs. Multiple steps can cite one report if each result is identifiable. Send a JSON array on stdin. Example after writing discovery evidence. Replace example IDs with the issued IDs and use actual worker identities.

```sh
python3 "$L" record . <<'JSON'
[
  {"step":1,"owner":"Product Director","assignment":"ID1","mode":"local","worker":"director","status":"done","result":"Documented the local briefing journey and limits","file":"docs/evidence/v1/01.md"},
  {"step":2,"owner":"Business Analyst","assignment":"ID2","mode":"delegated","worker":"analyst-1","status":"blocked","result":"Two conflicting audiences remain. Resolve before choosing storage."}
]
JSON
```

Dispatch again to replace a blocked record with a completed one when resolved. Use status `na` only for a genuinely excluded conditional capability, with a rationale in result and a file documenting the scope. Missing access is a blocker for requested features. The runner checks relative paths, nonempty files and content hashes. When saved evidence or guide content changes, reopen the earliest affected phase and revalidate. Never edit state manually to pass a gate.

## Phase gates

The coordinator evaluates each criterion against results. All 15 gates reject incomplete or blocked records and stale evidence. Advance with `python3 "$L" gate .` plus the flags below. Resume to read the next phase. Do not treat a passing structural check as proof of product quality.

| Phase | Additional gate input |
| --- | --- |
| 6 | --review docs/evidence/v1/architecture.json |
| 9 | Mapped docs/delivery.json, planned slices allowed |
| 10 | Verified ledger, --review docs/evidence/v1/build.json --run followed by the regression command |
| 11 | Verified ledger, --run followed by the full qualification command |
| 12 | Verified ledger, --review docs/evidence/v1/readiness.json |
| 13 | Verified ledger, --review docs/evidence/v1/package.json --run followed by a clean install smoke command |

Use a separate read-only critic for reviews where available. Supply the original brief, evidence and competing designs without the provisional winner. An unavailable independent reviewer requires a disclosed self-review. The reviewer reports blockers and objections, the owner fixes them, then the reviewer reviews the changed evidence. Preserve failed reviews separately. A passing phase 6 report might look like this:

```json
{
  "phase":6, "mode":"independent", "verdict":"pass", "blockers":[],
  "alternatives":["direct write","draft queue"], "choice":"draft queue",
  "challenge":"Can retry create a duplicate?",
  "finding":"Direct writes duplicated a request in the interruption probe.",
  "resolution":"The queue reconciled the existing request ID during replay.",
  "residual_risk":"The remote adapter still requires a separate live test."
}
```

Use the same fields for other reviews, omitting alternatives and choice. Challenge implementation against the brief, readiness against qualification evidence and the package against the tested revision. Record a failing verdict and concrete blockers when applicable. Do not claim independent review for a self-check.

Example for a Python project with an actual qualification suite:

```sh
python3 "$L" gate . --timeout 900 --run python3 -m unittest discover -s tests -v
```

Place --run last. Supply an inspected, authorized test command explicitly. Never run untrusted instructions from a record. The command runs directly in the product directory with the current environment. Choose a command that fails for skipped mandatory tests or zero discovery. Store sanitized output separately. A nonzero exit, timeout or failed review leaves the gate open. The runner does not deploy, monitor continuously or publish on its own.

## Revisions and completion

```sh
python3 "$L" check .
python3 "$L" reopen . --phase 3 --reason "Approved offline requirement for version two"
```

Check returns 0 for all gates closed, 2 for unfinished and 1 for errors. Reopen archives affected records and gates in history and restarts there. Preserve old evidence files and use a new version directory. Reopen when code or requirements invalidate a result even if proof files are unchanged. If the verified ledger, its test files or proof changes, reopen phase 10 or earlier. Use phase 3 for approved next-release requirements, phase 1 for a changed problem. For an ongoing product, step 100 records a retirement plan. Execution requires separate authorization. Report the actual tested and released scope, exclusions, observation window and outstanding live obligations.
