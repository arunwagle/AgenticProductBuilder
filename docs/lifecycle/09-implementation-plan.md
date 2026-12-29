# Phase 9 · Detailed implementation planning

[← Experience design](08-experience-design.md) · [All 15 phases](README.md) · [Implementation →](10-implementation.md)

Translate milestones into small, ordered changes in `docs/plan.md` and the machine-readable `docs/delivery.json` ledger.

## Step 61 · Break releases into implementation phases

**Owner** — Engineering Lead

Divide a release into increments that each demonstrate a useful behavior. Start with a narrow path through input, processing and output. Add persistence, integrations or scale after that path works. Define the demonstration that shows each increment is ready for its dependents.

**Evidence for review** — Map each phase to a demonstrable increment.

## Step 62 · Define commit-sized tasks

**Owner** — Engineering Lead

Assign a stable identifier such as C1 to each independently reviewable change. Describe the behavior it introduces, the boundary it touches and the test that establishes success. Split a task if its unrelated changes would need different rollback decisions or obscure the cause of a failure.

**Evidence for review** — Give each slice a stable ID, scope and expected change.

## Step 63 · Construct the dependency graph

**Owner** — Engineering Lead

List immediate prerequisites in each slice's `needs` array. Order entries so every dependency appears earlier and check for missing or circular references. If two slices depend on each other, isolate the shared interface first. Independent branches can then proceed with agreed fixtures.

**Evidence for review** — Confirm all dependencies exist and order is acyclic.

## Step 64 · Map tasks to requirements and acceptance cases

**Owner** — Business Analyst

List requirement IDs in each slice's `covers` array and connect the relevant acceptance cases in the plan. Starting from a requirement, find the implementing slice and proof. Starting from a slice, identify the user outcome it supports. Investigate unmapped requirements and changes with no stated purpose.

**Evidence for review** — Check traceability in both directions.

## Step 65 · Identify affected files, interfaces and tests

**Owner** — Developer

Identify source modules, public contracts, migration files, documentation and tests affected by the slice. Enter repository-relative test file paths in the ledger. Record which focused command will exercise the change and which wider regression suite protects existing behavior.

**Evidence for review** — List concrete change targets and focused checks per slice.

## Step 66 · Define checkpoints and completion gates

**Owner** — QA Engineer

Define what must pass before each dependent slice begins. Identify the last safe checkpoint, how to undo a failed software change without removing user data and what evidence must be preserved. Run the phase 9 ledger check while slices are still planned to catch dependency and coverage errors early.

**Evidence for review** — Record required proof, rollback and restart point per increment.

[← Experience design](08-experience-design.md) · [All 15 phases](README.md) · [Implementation →](10-implementation.md)
