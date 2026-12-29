# Phase 10 · Agentic implementation

[← Implementation plan](09-implementation-plan.md) · [All 15 phases](README.md) · [Testing and evaluation →](11-testing-and-evaluation.md)

Work through the ordered slices. Repeat review, testing and documentation for each change instead of waiting for the final build.

## Step 67 · Establish the baseline

**Owner** — Engineering Lead

Record the starting revision, existing local changes, toolchain and baseline test results. Reproduce known failures before modifying affected paths. For a new product with no previous suite, establish a startup or contract check and identify it as the initial baseline.

**Evidence for review** — Record starting revision, environment, regression results and existing failures.

## Step 68 · Implement foundational components

**Owner** — Developer

Implement only the configuration, startup, storage and shared interfaces needed for the first journey. Run with valid settings, then deliberately omit one required setting and confirm the failure is actionable. Keep optional services from becoming hidden requirements for basic startup.

**Evidence for review** — Demonstrate startup and core contracts with focused tests.

## Step 69 · Implement domain logic

**Owner** — Developer

Translate one rule at a time into a focused test and implementation. Exercise normal input, an exact boundary and an invalid combination. Assert the resulting state as well as the returned value, especially where a rejected request must leave an existing record unchanged.

**Evidence for review** — Exercise real business rules with positive and negative fixtures.

## Step 70 · Implement agents, tools, skills and memory

**Owner** — AI Architect

Connect the coordinator to scoped tools, validate proposals before effects and persist only the authorized context. Exercise a malformed tool response, a denied operation and a later request after memory correction. Demonstrate that a specialist cannot expand its own permissions or exceed the shared budget.

**Evidence for review** — Demonstrate scoped execution, validated results and state handling.

## Step 71 · Integrate services and interfaces

**Owner** — Developer

Connect each adapter to the domain contract and drive the primary journey from its real entry point. Label every external boundary as live, simulated or unavailable. For a MemoryCurator draft, checking JSON proves serialization. A separate import test is needed to establish that the receiving application accepts it.

Exercise only the selected existing connectors with authorized data and minimal scopes. If access has changed, revisit discovery. When using local fixtures, explicitly report that the live operation remains unverified. Do not build a replacement connector.

**Evidence for review** — Run the primary journey and distinguish live dependencies from substitutes.

## Step 72 · Review code and drive refactoring

**Owner** — Critic

Give the reviewer a focused diff, acceptance cases and test results. Ask which change could break a previously valid journey or leave partial state after failure. Convert credible counterexamples into regression tests, make the smallest corrective change and rerun the affected checks before closing findings.

**Evidence for review** — Record findings, fixes and regression results for changed paths.

## Step 73 · Synchronize documentation after each increment

**Owner** — Technical Writer

Update usage examples, diagrams and the delivery ledger as behavior lands. Record the slice ID in its proof file and include the environment, command and observed result. Run the documented example from a clean working directory. Preserve phase evidence separately so later documentation edits do not invalidate old snapshots.

**Evidence for review** — Match diagrams, usage, ledger and evidence to actual implementation.

[← Implementation plan](09-implementation-plan.md) · [All 15 phases](README.md) · [Testing and evaluation →](11-testing-and-evaluation.md)
