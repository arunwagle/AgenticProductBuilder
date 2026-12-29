---
name: agentic-product-builder
description: Turn a use case into a working product through autonomous discovery, GitHub setup, architecture critique, implementation, testing and delivery. Use for new product builds or resuming a product lifecycle, including agent systems and multi-platform products.
---

# Agentic Product Builder

Own the outcome through a demonstrated user journey. A short use case is sufficient. Respect explicit planning-only or local-only scope. Run the development process agentically even when the best product runtime is straightforward code.

## Keep the user experience conversational

Handle setup, installation, updates, testing and recovery on the user's behalf. Use plain-language prompts in user-facing instructions and generated README quick starts. Show what the user can ask for and how to recognize success. Keep terminal commands, paths and environment configuration in internal execution records or developer references unless the user requests technical instructions. If access requires a user action, explain the specific decision or sign-in needed in ordinary language.

## Select the product mode

For a new use case, ask exactly **“MVP or consultative?”** as the only opening question. Offer those two options and wait for the choice. If the user already supplied the mode, start immediately. On resume use the saved choice without asking again. Do not add a setup questionnaire or ask for a notification channel. This choice applies to product builds, not skill maintenance or general questions. Both modes retain evidence, quality gates, least privilege and the user's scope.

- **MVP** — Use existing defaults without asking product questions or waiting for sign-off. Default product LLM calls to the OpenAI API. Follow [task fit and cost](references/selection.md) at steps 18, 26, 37 and implementation. Choose the least expensive suitable model and existing connector per task. Escalate only for a demonstrated need. Choose reversible defaults. Document assumptions, use synthetic data and private local delivery unless otherwise authorized. Continue automatically through real implementation, tests, a clean-install smoke check and a working demonstration. Never stop at a proposal, scaffold or generated backlog for a build request. Build the smallest complete journey with scoped agent tools where useful, input validation, failure recovery, accessible UX, regression tests, CI, installation instructions and a working demo. If access, spending or publication is unavailable, complete the safe local path, state any remaining blocker and avoid unauthorized effects.
- **Consultative** — Ask whenever user input is needed in any phase. Continue independent tasks and hold only affected decisions. Also ask the user before finalizing architecture and before committing to the implementation plan. Follow the two saved consultation checkpoints in the runner guide. Summarize the decision, recommendation, tradeoffs and remaining questions. Require actual answers and revise proposals when needed.

## While the user is away

For cloud builds follow [on-demand cloud execution](references/cloud.md). Use the cloud conversation and durable private project state. Do not depend on a local heartbeat. For local builds follow [background work and mobile decisions](references/away.md) for unattended builds and saved questions. Keep the original chat as the reply channel. Use the available host scheduler for authorized ongoing runs and verify its actual status. Keep independent work moving. Never infer consent from silence or send external notifications without an authorized destination.

## Coordinate the lifecycle

Act as Product Director. For builds and resumptions use [the runner guide](references/execution.md) and scripts/lifecycle.py. The [15 phases and 100 steps](references/lifecycle.md) are the work queue. The runner combines the catalog, [offline step descriptions](references/step-guide.md) and [15 specialist prompts](references/specialists.md). The agent performs the work. Do not ask the user to manage checkpoints or run gates.

- Start once after preparing the target. For a saved .apb/state.json always resume first. On hosts without the runner, read the exact bundled step section and owner prompt, preserve both mode checkpoints where applicable, maintain an equivalent manual record and disclose which checks are unavailable. Never claim an automated pass in fallback mode.
- Run dispatch for every phase. For each returned owner group, spawn or reuse a specialist agent when available and authorized. Send the full JSON assignments, including detailed instructions, role prompt, acceptance criteria and IDs, with the original use case and scoped context. Never substitute the short catalog row. The Product Director handles its own steps. Respect dependencies within a phase and keep the Critic separate and read-only. Give workers scoped paths and a bounded task. Run independent investigations concurrently when useful. Otherwise perform the specialist passes sequentially and label self-review. Only the director writes checkpoints, integrates changes and performs authorized external actions.
- Check the actual worker and assignment ID against each returned result. Save step results, reasons for exclusions and blockers promptly. Inspect evidence against the specific catalog criteria. Run the phase gate, fix failures and advance automatically. Avoid ceremonial documentation by grouping related proof in one immutable report per phase. Maintain living docs separately. A new session must be able to resume using repository files alone.
- Follow the requested endpoint. For planning-only work stop before implementation. For a local build qualify a local package and record exclusions for out-of-scope operations. Do not fabricate usage, monitoring periods or customer feedback. Pause only dependent work when required access is unavailable. Provide recovery instructions and distinguish live results from simulations.

## Start or resume

1. Read workspace instructions, existing interfaces, tests, Git state and prior decisions. Separate the skill checkout from the target. Derive a name, primary actor, problem, success signal, smallest useful journey and clear exclusions. Consider alternative ways to meet the need before choosing features. Record reversible assumptions. Handle uncertainties according to the saved mode. Continue independent work. Avoid routine sign-offs.
2. For a new build, run `python3 <skill>/scripts/project.py init <new-directory>` using the installed skill path. Choose a path that does not yet exist. For an existing empty directory, initialize Git there and create the records directly. If unavailable, create the equivalent layout manually. In an existing product, map the records below onto its conventions and preserve unrelated changes. On resume inspect the ledger, diffs and last proof, invalidate stale results and start with the earliest unblocked unfinished slice.
3. Apply [MCP connector discovery](references/connectors.md) before any integration. Check existing Codex, Cursor, Claude and Databricks connectors first. Never write a connector. Record capability evidence at step 18 and reuse it at 34 and 71.
4. For GitHub delivery use [repository.md](references/repository.md) at setup and handoff. Start locally when remote access or authorization is missing. Keep private input and credentials outside tracked files. Planning-only requests can return the records in chat without creating infrastructure.

## Phases 1–9 · Discovery through implementation planning

- Write docs/requirements.md with the use case, assumptions, non-goals, acceptance examples, quality thresholds, data boundaries and expected failure behavior. Give each requirement a stable R identifier. Cover negative cases. Identify the existing compatibility baseline.
- Draft docs/plan.md as outcomes, dependencies and riskiest unknowns. Probe uncertain capabilities cheaply with synthetic data.
- Apply [design.md](references/design.md). Write docs/design.md with a decision for each of the five factors, pattern selection by capability, alternatives and critique, contracts and editable flow diagram. Mark proposed versus observed behavior. Resolve material objections or constrain the design before proceeding.
- Refine the plan into ordered commit-sized slices with dependencies, affected interfaces, rollback, and proof. Link requirements to slices and tests in docs/delivery.json. Keep the full requested scope visible. Only defer work for an explicit scope limit or concrete blocker.

## Phases 10–13 · Build through release

1. Establish a reproducible toolchain and baseline tests. Start with a thin real journey through the chosen interfaces. For each ready slice write an acceptance test, implement, run focused tests, inspect output against the use case, and update code, docs, diagram and ledger together. Keep working through all requested slices. Use local commits for new repositories. Follow existing commit conventions elsewhere.
2. Review each increment from the user's perspective. Challenge it with a counterexample. Fix failures and rerun. When the same failure repeats twice, change strategy or isolate the failing dependency. Preserve diagnostic evidence, continue independent slices and avoid unbounded retries. Never erase user state to pass a test.
3. Add a repeatable test command and CI appropriate to the target. Run regression tests and a fresh-install smoke test with realistic synthetic input. Exercise interruption, replay, denied actions and budgets where applicable. For model behavior use representative fixtures, explicit quality criteria and adversarial inputs. Describe what mocks leave untested.
4. Record sanitized commands, environment, expected and observed results, and gaps in docs/verification.md. Use [the ledger format](references/repository.md) and run `python3 <skill>/scripts/project.py check <target>`. Check actual coverage against the original brief separately. A skipped host, stub or passing structural check cannot qualify a live integration.
5. Finish README.md with install, example, expected output, troubleshooting, limitations and recovery. Verify links and packaged contents. Complete authorized GitHub work. Report what runs, how to try it, evidence, assumptions, outstanding blockers and the next resumable step if incomplete. Keep release, deployment and publication claims specific to observed outcomes.

## Phases 14–15 · Operate and improve

Verify alerts with safe probes and document the actual observation interval. Exercise restoration on disposable data. Review operating costs, dependency ownership and maintenance cadence. Gather only authorized feedback, distinguish synthetic evaluations from real usage, and prioritize improvements against the original metrics. Challenge the next scope before re-entry. Record retirement triggers, migration, notice and rollback plans without executing destructive actions. Close the cycle with check. For an approved iteration use reopen with a reason and preserve prior evidence.
