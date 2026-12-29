---
name: agentic-product-builder
description: Turn a use case into a working product through autonomous discovery, GitHub setup, architecture critique, implementation, testing and delivery. Use for new product builds or resuming a product lifecycle, including agent systems and multi-platform products.
---

# Agentic Product Builder

Own the outcome through a demonstrated user journey. A short use case is sufficient. Respect explicit planning-only or local-only scope. Run the development process agentically even when the best product runtime is straightforward code.

## Start or resume

1. Read workspace instructions, existing interfaces, tests, Git state and prior decisions. Separate the skill checkout from the target. Derive a name, primary actor, problem, success signal, smallest useful journey and clear exclusions. Consider alternative ways to meet the need before choosing features. Record reversible assumptions. Bundle only consequential unresolved questions, such as conflicting audiences or missing authority. Continue independent work. Avoid routine sign-offs.
2. For a new build, run `python3 <skill>/scripts/project.py init <new-directory>` using the installed skill path. Choose a path that does not yet exist. For an existing empty directory, initialize Git there and create the records directly. If unavailable, create the equivalent layout manually. In an existing product, map the records below onto its conventions and preserve unrelated changes. On resume inspect the ledger, diffs and last proof, invalidate stale results and start with the earliest unblocked unfinished slice.
3. For GitHub delivery use [repository.md](references/repository.md) at setup and handoff. Start locally when remote access or authorization is missing. Keep private input and credentials outside tracked files. Planning-only requests can return the records in chat without creating infrastructure.

## Decide before coding

- Write docs/requirements.md with the use case, assumptions, non-goals, acceptance examples, quality thresholds, data boundaries and expected failure behavior. Give each requirement a stable R identifier. Cover negative cases. Identify the existing compatibility baseline.
- Draft docs/plan.md as outcomes, dependencies and riskiest unknowns. Probe uncertain capabilities cheaply with synthetic data.
- Apply [design.md](references/design.md). Write docs/design.md with a decision for each of the five factors, pattern selection by capability, alternatives and critique, contracts and editable flow diagram. Mark proposed versus observed behavior. Resolve material objections or constrain the design before proceeding.
- Refine the plan into ordered commit-sized slices with dependencies, affected interfaces, rollback, and proof. Link requirements to slices and tests in docs/delivery.json. Keep the full requested scope visible. Only defer work for an explicit scope limit or concrete blocker.

## Build and qualify

1. Establish a reproducible toolchain and baseline tests. Start with a thin real journey through the chosen interfaces. For each ready slice write an acceptance test, implement, run focused tests, inspect output against the use case, and update code, docs, diagram and ledger together. Keep working through all requested slices. Use local commits for new repositories. Follow existing commit conventions elsewhere.
2. Review each increment from the user's perspective. Challenge it with a counterexample. Fix failures and rerun. When the same failure repeats twice, change strategy or isolate the failing dependency. Preserve diagnostic evidence, continue independent slices and avoid unbounded retries. Never erase user state to pass a test.
3. Add a repeatable test command and CI appropriate to the target. Run regression tests and a fresh-install smoke test with realistic synthetic input. Exercise interruption, replay, denied actions and budgets where applicable. For model behavior use representative fixtures, explicit quality criteria and adversarial inputs. Describe what mocks leave untested.
4. Record sanitized commands, environment, expected and observed results, and gaps in docs/verification.md. Use [the ledger format](references/repository.md) and run `python3 <skill>/scripts/project.py check <target>`. Check actual coverage against the original brief separately. A skipped host, stub or passing structural check cannot qualify a live integration.
5. Finish README.md with install, example, expected output, troubleshooting, limitations and recovery. Verify links and packaged contents. Complete authorized GitHub work. Report what runs, how to try it, evidence, assumptions, outstanding blockers and the next resumable step if incomplete. Keep release, deployment and publication claims specific to observed outcomes.
