<!-- Generated from docs/lifecycle by scripts/sync_guides.py -->

# Phase 1 · Product ideation and discovery


Turn the initial idea into a problem worth solving. Capture the reasoning in a short product brief.

## Step 1 · Capture the use case

**Owner** — Product Director

Write the request in the user's terms. Describe who starts the task, what they supply, what they expect back and which actions they permit. For example, a private assistant might turn selected notes into a morning briefing and leave album requests as local drafts. Preserve the original request alongside your interpretation.

**Evidence for review** — Brief preserves the requested outcome, inputs and constraints.

## Step 2 · Identify the problem

**Owner** — Business Analyst

Reconstruct the last time the user attempted the task. Walk through the tools, handoffs and repeated decisions, then identify where effort or errors accumulate. If the user currently scans five note folders each morning, measure the time spent finding relevant entries before proposing a summarizer.

**Evidence for review** — Describe the current workaround, friction and impact.

## Step 3 · Identify users and personas

**Owner** — Researcher

Separate the person initiating the workflow from people whose data appears in it and people receiving its output. Describe each person's goals, capabilities and access limits. In a family album workflow, the organizer can select photographs while relatives pictured in them may have distinct sharing preferences.

**Evidence for review** — Distinguish users, affected people and their needs.

## Step 4 · Discover adjacent use cases

**Owner** — Researcher

Vary one dimension of the original journey at a time, such as timing, audience or input format. A weekly digest might reuse the morning briefing workflow. Sending a digest to a group introduces a new audience. Mark each scenario as requested, inferred or deferred so discovery does not silently expand the build.

**Evidence for review** — Separate requested scenarios from optional ideas.

## Step 5 · Research products and alternatives

**Owner** — Researcher

Compare the existing manual process, a readily available product and a plausible custom solution on the same task. Check supported inputs, offline behavior, export options and recurring costs. Save source links and observation dates. Identify claims that still need a hands-on trial.

**Evidence for review** — Compare current practice and available options using dated evidence or flag unknowns.

## Step 6 · Identify differentiators

**Owner** — Product Manager

For each proposed advantage, name the user problem it addresses and the evidence that would demonstrate improvement. For example, source links could reduce time spent verifying a briefing. Remove advantages that cannot be distinguished from the current workaround in a realistic comparison.

**Evidence for review** — Tie each proposed advantage to an unmet user need.

## Step 7 · Define vision and success

**Owner** — Product Director

Write a one-sentence promise and pair it with a measurable outcome. An illustrative target is to reduce median briefing preparation from ten minutes to three over two weeks, with zero unintended shares. Label estimated baselines and explain how the first observations will replace them.

**Evidence for review** — Specify a measurable outcome, baseline or measurement plan, target and time window.

# Phase 2 · Product initialization


Create a reproducible workspace with clear ownership. Keep setup instructions in the README and operating conventions in `AGENTS.md`.

## Step 8 · Choose name and description

**Owner** — Product Manager

Choose a working name that is easy to distinguish in a repository list and a command line. Check the intended namespace for collisions. Write a short description naming the audience, action and benefit, then use consistent names for the repository, package and executable.

**Evidence for review** — Record a distinct name and one-sentence value proposition.

## Step 9 · Create or connect the GitHub repository

**Owner** — DevOps Engineer

Inspect the active account, existing remotes, branch and destination before creating anything. Confirm the intended visibility and authority to push. For an existing repository compare its identity with the brief. After a failed network request, inspect the destination before retrying so a successful creation is not repeated.

Check existing GitHub MCP tools and managed connectors first. For repository administration, use an already authorized host tool or GitHub CLI if necessary. Do not build an integration for this setup task.

**Evidence for review** — Verify owner, visibility and remote against authorization, or document local-only scope.

## Step 10 · Establish repository conventions

**Owner** — Engineering Lead

Place source, tests, fixtures, documentation and deployment files where contributors can find them. Define who owns shared contracts, how changes reach the main branch and which generated files stay local. Keep private examples, credentials and temporary build products out of version control.

**Evidence for review** — Identify source, tests, docs, ownership and branch policy.

## Step 11 · Initialize the development environment

**Owner** — DevOps Engineer

Start in a clean directory and install the smallest supported toolchain. Pin dependencies where reproducibility matters, run a minimal startup command and record the versions that actually worked. Repeat from a fresh checkout to catch dependencies supplied accidentally by the developer's machine.

**Evidence for review** — Record runnable bootstrap commands and dependency versions.

## Step 12 · Create the documentation index

**Owner** — Technical Writer

Give readers a path from the README to setup, requirements, design decisions, delivery status and test evidence. Explain which document is authoritative when a historical plan differs from the current implementation. Open every relative link from the repository root and check that filenames match case exactly.

**Evidence for review** — Link decision, planning and verification records from the README.

## Step 13 · Define coding and agent instructions

**Owner** — Engineering Lead

Write the commands for formatting, focused tests and full verification. Define allowed edit areas, how specialists return findings and who can merge overlapping changes. Include a concrete stop condition, such as encountering a destructive migration outside the agreed scope, and explain which independent work can continue.

**Evidence for review** — Record change boundaries, formatting, checks and escalation rules.

# Phase 3 · Requirements engineering


Translate the brief into testable promises in `docs/requirements.md`. Keep examples and exclusions next to the relevant requirement.

## Step 14 · Specify functional requirements

**Owner** — Business Analyst

Give each behavior a durable identifier such as R1. State the trigger, preconditions, expected output and prohibited effects. For example, when a user selects local notes, the assistant creates a dated briefing with source references and leaves the original notes unchanged. Keep identifiers stable as wording evolves.

**Evidence for review** — Assign stable IDs to observable behaviors.

## Step 15 · Specify non-functional requirements

**Owner** — Solution Architect

Replace terms like fast or reliable with measurements. Specify the workload, target device, percentile, sample size and failure threshold. A draft target might require the 95th percentile of startup time to stay below two seconds on a named device. Check whether the target includes first-run setup.

**Evidence for review** — Set measurable thresholds and test conditions.

## Step 16 · Map journeys and workflows

**Owner** — UX Designer

Trace the sequence from the user's first action through the system response to confirmation. Add branches for missing data, denial, cancellation and retry. For a draft workflow, make clear how the user discovers that a draft was saved and whether another attempt creates a separate copy.

**Evidence for review** — Trace actors from entry to success, failure and recovery.

## Step 17 · Define rules and constraints

**Owner** — Business Analyst

Turn policy statements into examples near the boundary. If a daily spending cap applies, describe a request below the cap, one exactly at it and one that exceeds it. State how competing instructions are resolved, who may grant an exception and how the outcome is recorded.

**Evidence for review** — Give examples for boundaries, conflicting rules and exceptions.

## Step 18 · Specify data and integration needs

**Owner** — Solution Architect

Inventory every input and output, including third-party APIs and local files. Record format, identity, ownership, freshness, permissions and expected availability. For each unavailable source, decide whether the product should stop, return a partial result with a warning or use an authorized cached copy.

Before designing any integration, inventory existing MCP tools and managed connectors in Codex, Cursor, Claude and Databricks for each exact operation. Distinguish an available development tool from a connector usable by the deployed product. Record a source, permitted scopes and a safe capability check or the reason access is unknown. Do not write a connector.

**Evidence for review** — List sources, owners, formats, permissions and availability assumptions.

## Step 19 · Identify security, privacy and compliance obligations

**Owner** — Security Reviewer

Trace sensitive information through collection, processing, memory, logs, backups and export. Identify who needs access and how correction or deletion propagates. Link each obligation to an enforcement point and verification method. Record open jurisdiction or consent questions for qualified review before affected processing begins.

**Evidence for review** — Map sensitive flows to controls and flag unresolved obligations.

## Step 20 · Write acceptance cases

**Owner** — QA Engineer

Write cases with a starting state, action and observable outcome. Include one ordinary success, a useful boundary and a denial or failure where relevant. For a draft-only assistant, assert both that a valid draft exists and that the outbound delivery count remains zero.

**Evidence for review** — Link each requirement to expected results including edge and denial cases.

## Step 21 · Prioritize and bound the MVP

**Owner** — Product Manager

Choose the smallest set of capabilities that completes the promised journey with its essential controls. Explain what breaks if each item is removed. Keep requested work outside the first release visible in a later milestone and distinguish it from ideas that were never part of the request.

**Evidence for review** — Separate essential capabilities, later work and exclusions with rationale.

# Phase 4 · Product planning


Convert requirements into a feasible roadmap. Record sequencing, assumptions and risks in `docs/plan.md`.

## Step 22 · Decompose capabilities into features

**Owner** — Product Manager

Group related requirements by the outcome the user can achieve. Break each capability into independently demonstrable features, such as selecting notes, generating a draft and checking sources. Give cross-cutting controls such as access checks explicit coverage wherever they affect a feature.

**Evidence for review** — Map each feature to a requirement and user outcome.

## Step 23 · Identify capability dependencies

**Owner** — Engineering Lead

Draw a prerequisite arrow only when the downstream work actually depends on the upstream result. Identify work that can proceed against a stable fixture while an integration is pending. Tag external dependencies with an owner and state what remains unverified until access is available.

**Evidence for review** — Show ordering, external prerequisites and potential blockers.

## Step 24 · Define releases and milestones

**Owner** — Product Manager

Define each milestone by a demonstration someone can repeat. An early milestone might generate a briefing from synthetic notes, while the next uses an authorized local folder. State the required evidence, supported environment and unresolved conditions that would prevent progression.

**Evidence for review** — Give each milestone a deliverable and exit criteria.

## Step 25 · Order implementation priorities

**Owner** — Product Director

Start with a thin journey that tests the riskiest assumption and delivers something observable. Compare the benefit of early feedback with the cost of delaying other work. For example, prove an offline model fits the device before building several interfaces around its expected latency.

**Evidence for review** — Explain sequencing by value, risk and dependencies.

## Step 26 · Estimate effort and operating cost

**Owner** — DevOps Engineer

Estimate one-time build effort separately from recurring infrastructure and per-use charges. Model low, expected and peak workloads using requests per day, tokens per request, storage growth and retry rates where relevant. Show the units and price assumptions so a changed usage estimate can be recalculated.

**Evidence for review** — Show workload assumptions, build effort, infrastructure and usage ranges.

## Step 27 · Assess technical risks

**Owner** — Solution Architect

Describe each risk as a condition and a consequence. If a model exceeds available memory, startup may fail on the smallest supported host. Assign an owner, a measurable warning threshold, an early experiment and a fallback. Revisit the estimate when the experiment produces evidence.

**Evidence for review** — Record impact, likelihood, mitigation, trigger and owner.

## Step 28 · Publish the roadmap and backlog

**Owner** — Product Manager

Order the backlog by milestone and connect each item to its requirement, prerequisite and acceptance case. Give blocked items a specific unblock condition. Check that the roadmap describes the same scope as the detailed backlog and that no required feature disappeared during prioritization.

**Evidence for review** — Link prioritized work to milestones and requirements.

# Phase 5 · Agentic architecture and design


Decide which product capabilities benefit from reasoning. Record decisions in `docs/design.md` and keep development roles separate from runtime agents.

## Step 29 · Identify judgment tasks

**Owner** — AI Architect

Walk through the user journey and mark decisions that depend on context or ambiguous evidence. Choosing the most relevant notes may require judgment. Validating a date has a precise rule. For each proposed model call, describe how its output would improve on the simplest baseline.

**Evidence for review** — For each ambiguous decision name the evidence and expected benefit.

## Step 30 · Separate reasoning from execution

**Owner** — AI Architect

Define a structured proposal that reasoning can produce and a separate function that validates it. A model might suggest an album title and source IDs. Code should validate ownership, allowed IDs and destination before writing anything. Include a rejected proposal and the expected safe response.

**Evidence for review** — Show where deterministic validation precedes effects.

## Step 31 · Identify coordinators and specialists

**Owner** — AI Architect

Name the component responsible for preserving user intent, reconciling conflicting findings and returning the final result. Assign narrow tasks to specialists only where they add value. Sketch what happens when one specialist is unavailable or disagrees with another and identify who makes the final decision.

**Evidence for review** — Assign accountability for decisions and final results.

## Step 32 · Select agentic patterns

**Owner** — AI Architect

Use a chain for fixed stages, routing for distinct intents and parallel calls for independent evidence. Choose a coordinator when the next assignment depends on prior results. Add retrieval for source grounding or a bounded critic loop for subjective quality. Explain why each added interaction justifies its cost and latency.

**Evidence for review** — Justify each pattern against a simpler baseline.

## Step 33 · Bound agent responsibilities

**Owner** — Security Reviewer

Create a permissions table for each role showing readable inputs, writable resources, allowed tools, audience and maximum spend. Define limits for elapsed time and retries. Enforce these limits at the tool boundary and demonstrate a denied action, such as a summarizer attempting to publish a draft.

**Evidence for review** — Map least privileges, budgets and prohibited actions to roles.

## Step 34 · Define tools, skills and integrations

**Owner** — AI Architect

Describe each tool with a versioned request, response, failure and possible side effect. Distinguish read-only lookups from operations that change durable state. For integrations such as MemoryCurator, verify the real import contract before assuming a locally generated draft can be consumed directly.

Reuse the verified connector selections from step 18. Check the actual tool schema, data boundary, authentication, rate limits and denial paths. Document unsupported operations and choose a labeled local fallback where feasible. Never generate a custom connector or substitute a direct API wrapper.

**Evidence for review** — Specify allowed inputs, outputs, side effects and failure modes.

## Step 35 · Define delegation contracts

**Owner** — AI Architect

Specify what the coordinator sends, including task ID, relevant evidence references, allowed actions and remaining budget. Define the result, uncertainty and error fields. Explain who may cancel work, what happens to a late result and when a full handoff transfers responsibility to another owner.

**Evidence for review** — Specify message schemas, deadlines, cancellation and return of control.

## Step 36 · Apply the five architecture factors

**Owner** — Solution Architect

Write five linked decisions. Identify where proposals are validated, who owns delegated work, which permissions limit autonomy, how memory is corrected or deleted and how interrupted work resumes. For each decision record one rejected alternative, an enforcement point and a test that could expose a faulty assumption.

**Evidence for review** — Record reasoning, delegation, autonomy, memory and durability decisions with tests.

## Step 37 · Choose models and inference strategy

**Owner** — AI Architect

Run the same representative examples through each feasible model configuration. Compare factual accuracy, response time, memory, privacy and cost per successful task. Record model and configuration versions. Define the behavior if inference is unavailable, especially when a remote fallback would cross a data boundary.

**Evidence for review** — Compare quality, latency, privacy, spend and fallback behavior.

## Step 38 · Define evaluation and stopping rules

**Owner** — QA Engineer

Define what counts as success, which errors justify another attempt and how many revisions are permitted. Stop when the result meets the rubric, the budget runs out or no new evidence is available. Specify how the user sees partial progress and whether any effects have already occurred.

**Evidence for review** — Set observable success criteria, retry caps and safe failure outcomes.

# Phase 6 · Architecture critique and selection


Compare viable designs against the same journey. Save the decision, rejected options and a phase 6 review report.

## Step 39 · Develop competing designs

**Owner** — Solution Architect

Sketch a simple baseline and a materially different alternative. For example, compare a single local pipeline with a coordinator that calls scoped tools. Trace the same input, output, error and recovery scenario through both. Include enough detail to estimate resource use and identify where each option can fail.

**Evidence for review** — Describe two viable candidates for the same journey including a simple baseline.

## Step 40 · Evaluate designs consistently

**Owner** — Business Analyst

Eliminate candidates that violate mandatory constraints before scoring the survivors. An illustrative weighting assigns 20% to suitability, 15% each to reliability and privacy, 10% each to maintenance, scalability, cost and performance, and 5% each to implementation complexity and extensibility. Vary uncertain scores to see whether the winner changes.

**Evidence for review** — Apply shared constraints and justified weights to all candidates.

## Step 41 · Challenge each architecture independently

**Owner** — Critic

Give the critic the original brief, evidence and candidate designs, withholding the preferred choice where practical. Ask for the strongest argument in favor of each candidate and one concrete scenario that breaks it. Record severity, mitigation and review mode. Disclose self-review when an independent reviewer is unavailable.

**Evidence for review** — Record review provenance, strongest case, counterexample and severity per option.

## Step 42 · Identify failure modes and hidden assumptions

**Owner** — Security Reviewer

Follow one failure from its trigger to its final user-visible effect. A timeout after saving a draft can leave the caller unsure whether the write succeeded. Identify what each component knows, where duplication becomes possible, how reconciliation works and what risk remains after mitigation.

**Evidence for review** — Trace plausible failures through controls and residual risks.

## Step 43 · Probe technical feasibility

**Owner** — Developer

Build a disposable experiment around the uncertainty most likely to change the decision. For example, interrupt a write immediately after persistence and retry with the same request ID. Record the exact command, environment, expected result and observation. Avoid generalizing a successful local trial to untested hosts.

**Evidence for review** — Capture reproducible experiments, results and unsupported assumptions.

## Step 44 · Compare tradeoffs

**Owner** — Solution Architect

Compare candidates at the same volume, concurrency and quality level. Include setup burden, ongoing maintenance, recovery work and the cost of failed attempts. Identify the point at which a more complex option becomes worthwhile and distinguish measured values from projections.

**Evidence for review** — Explain cost, scaling, maintenance and reliability under the same workload.

## Step 45 · Select and record the architecture

**Owner** — Product Director

Write a decision record explaining which evidence determined the choice and which objections remain. Address blocking findings before recording a passing review. Include alternatives and the selected option in the phase 6 JSON report. Name a concrete trigger for reopening the decision, such as workload growth beyond measured capacity.

**Evidence for review** — Resolve material objections and document rationale, dissent and reconsideration triggers.

# Phase 7 · Technical system design


Turn the selected architecture into concrete contracts, diagrams and recovery policies that developers can implement.

## Step 46 · Select the technology stack

**Owner** — Solution Architect

Map each proposed language, framework, database and runtime to a specific requirement. Check supported operating systems, maintenance status, licensing and upgrade paths. Prove that the smallest viable combination starts on the target platform and document why any additional service is needed.

**Evidence for review** — Record compatibility, maintenance, license and platform constraints.

## Step 47 · Define components and service boundaries

**Owner** — Solution Architect

Draw components around responsibilities and ownership of state. Name the one component allowed to change each authoritative record and show how others request updates. Look for circular calls or multiple writers. Keep a capability inside the same process when a separate service has no clear operational benefit.

**Evidence for review** — Show responsibility, dependency direction and state ownership.

## Step 48 · Design application and deployment topology

**Owner** — Solution Architect

Create an editable diagram showing how a request moves from the interface through validation, reasoning, storage and delivery. Mark process boundaries, network crossings and where credentials are used. Add a deployment view for each supported host so operators can identify which services must be available together.

**Evidence for review** — Diagram request paths, runtime placement and trust boundaries.

## Step 49 · Design data models

**Owner** — Developer

Identify entities, keys, relationships and invariants. A draft might belong to one user and reference several immutable source revisions. Specify how a correction affects existing drafts, what deletion removes and how older records migrate. Test a migration against representative data before relying on it.

**Evidence for review** — Specify entities, relationships, invariants and migration strategy.

## Step 50 · Define APIs, events and contracts

**Owner** — Developer

Provide sample requests, successful responses and structured errors. State which fields are required, how duplicates are detected and which changes remain compatible with old clients. For asynchronous events, document ordering assumptions and how consumers identify a previously processed event.

**Evidence for review** — Provide versioned success and error examples with compatibility rules.

## Step 51 · Design access and secret management

**Owner** — Security Reviewer

Trace a request from identity verification through the resource-level authorization decision. Identify where secrets are provisioned, stored and rotated. Show how access is revoked for active sessions and background jobs. Include a denial path that reveals no sensitive record contents in logs or error messages.

**Evidence for review** — Trace authentication, authorization, rotation, revocation and denial paths.

## Step 52 · Design failure recovery

**Owner** — Engineering Lead

Set timeouts and retry limits by operation. A failed read can often be repeated safely. A write with an unknown outcome requires checking the destination using a stable request identifier first. Define how to resume from a checkpoint and how to contain a failure when compensation is impossible.

**Evidence for review** — Define timeout, retry, idempotency and reconciliation policies.

## Step 53 · Plan logs, metrics and traces

**Owner** — Operations Analyst

Start with diagnostic questions such as why a job stalled or which stage exceeded its budget. Choose correlation IDs, duration metrics and error categories that answer them. Show a sample trace with sensitive input removed and specify retention, access and the conditions that should trigger investigation.

**Evidence for review** — Connect sanitized signals to failure detection and diagnostics.

## Step 54 · Size infrastructure

**Owner** — DevOps Engineer

Estimate peak concurrency, memory per worker, temporary storage and network usage. Include headroom for retries and overlapping jobs. Compare the estimate with host limits, then specify when to queue, reduce concurrency or reject new work. Label every target that still needs a real capacity test.

**Evidence for review** — Document capacity assumptions, quotas and supported deployment targets.

# Phase 8 · User experience and interface design


Show how the same product contract appears on each requested interface. Save examples that reviewers can inspect.

## Step 55 · Identify interaction channels

**Owner** — UX Designer

Map each requested channel to a task and operating environment. A phone user might capture a note, while a TV user browses an album with a remote. Account for input method, screen size, privacy and connectivity. Limit the initial build to the channels included in the release scope.

**Evidence for review** — Map requested surfaces to users and environments.

## Step 56 · Design navigation and information hierarchy

**Owner** — UX Designer

Arrange actions and information by what the user needs to do most often. Show entry, current state, location of saved results and the route back after inspecting details. For a CLI, apply the same logic to command names, help text, output paths and follow-up commands.

**Evidence for review** — Show entry points, discoverability and return paths.

## Step 57 · Design primary journeys

**Owner** — UX Designer

Walk through the most important task from entry to confirmation on each supported surface. Specify what the user sees before any consequential action and how to cancel or correct it. Verify that equivalent actions share the same meaning across clients even when navigation differs.

**Evidence for review** — Walk through a representative task on each supported surface.

## Step 58 · Prototype the experience

**Owner** — UX Designer

Create the smallest inspectable example that resolves uncertainty about the interaction. A wireframe can test navigation, a CLI transcript can test discoverability and a chat example can show how ambiguity is handled. Label simulated responses so a prototype cannot be mistaken for working integration evidence.

**Evidence for review** — Provide inspectable wireframes, interaction samples or CLI transcripts.

## Step 59 · Define design and accessibility standards

**Owner** — UX Designer

Define shared terminology, spacing, contrast, focus behavior and feedback conventions as applicable. Check keyboard access on the web, touch targets on mobile and remote navigation on TV. For text interfaces, provide meaningful exit codes and avoid conveying status through color alone.

**Evidence for review** — Document reusable conventions and applicable accessibility checks.

## Step 60 · Design alternate states

**Owner** — UX Designer

Describe what the user sees while waiting, when no data is available, when a source fails and after a cancellation. Offer one clear next action for each state. Distinguish an empty result from an unavailable source so users know whether retrying could change the outcome.

**Evidence for review** — Show loading, empty, error and recovery behavior with next actions.

# Phase 9 · Detailed implementation planning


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

# Phase 10 · Agentic implementation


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

# Phase 11 · Testing and evaluation


Demonstrate the complete user journey and its failure paths. Capture reproducible results and skipped targets in `docs/verification.md`.

## Step 74 · Run unit tests

**Owner** — QA Engineer

Isolate a rule or transformation and test representative values, exact limits, empty input and malformed data. Prefer assertions on observable behavior so implementation details can change. Run each new regression case against the original failure when possible to confirm it detects the defect.

**Evidence for review** — Record results for core rules and boundary cases.

## Step 75 · Run integration tests

**Owner** — QA Engineer

Exercise both sides of a contract using disposable dependencies. Verify data survives serialization, adapters translate errors consistently and a rejected operation leaves no partial write. Repeat with a dependency unavailable and state which behavior still depends on a simulated service.

**Evidence for review** — Verify cross-component contracts and error propagation.

## Step 76 · Run end-to-end journeys

**Owner** — QA Engineer

Begin with a fresh user state and realistic synthetic inputs. Invoke the same interface a user would, follow the workflow to completion and independently inspect the result. Check for unintended effects such as altered source files, unrequested network activity or duplicate deliveries.

**Evidence for review** — Assert observable outputs and side effects from a clean starting state.

## Step 77 · Run regression and compatibility checks

**Owner** — QA Engineer

Run the baseline suite and new cases on each supported operating system, client and runtime version. Compare test counts, skipped cases and outcomes with step 67. Investigate missing tests even when the command exits successfully. Keep unsupported or unavailable targets visibly unverified.

**Evidence for review** — Compare with the baseline per supported environment and disclose skips.

## Step 78 · Measure performance and scalability

**Owner** — QA Engineer

Define dataset size, concurrency, warm-up and measurement interval. Increase load until the target workload is reached or a bottleneck appears. Report percentile latency, throughput, peak memory and cost per successful operation. Compare with step 15 and document behavior when capacity is exhausted.

**Evidence for review** — Compare latency, throughput and resource consumption with workload targets.

## Step 79 · Test security and privacy

**Owner** — Security Reviewer

Use disposable identities and synthetic private records to test allowed and denied access. Verify that another user's data stays isolated and that logs, exports and errors omit restricted fields. Exercise correction, deletion and retention behavior across derived records and caches where applicable.

**Evidence for review** — Verify denied access, isolation, redaction and retention controls.

## Step 80 · Evaluate agent behavior

**Owner** — QA Engineer

Build a fixed evaluation set with reference facts, ambiguous requests, stale memory and notes containing untrusted instructions. Measure grounded claims, task completion, correct tool selection, unauthorized actions, latency, token spend and termination. Repeat variable cases and report failures individually so averages cannot hide a prohibited action.

**Evidence for review** — Measure grounding, tool use, memory, quality, budget and termination on representative and hostile inputs.

## Step 81 · Exercise interruption and recovery

**Owner** — QA Engineer

Interrupt a disposable job before a write, immediately after it and before completion is acknowledged. Restart using the saved checkpoint and inspect the destination independently. Verify the final output appears once, earlier work remains intact and retries stop at the configured limit. Record any manual reconciliation still required.

**Evidence for review** — Inject failures and verify restart, reconciliation and duplicate prevention.

# Phase 12 · Product review and hardening


Compare results with the original commitments and decide which release claims the evidence supports.

## Step 82 · Audit requirements coverage

**Owner** — Business Analyst

Return to the original use case and trace every promised behavior to a requirement, acceptance case and observed result. Distinguish designed, implemented, tested, verified, production-qualified and released states. Highlight unsupported claims, especially where a passing local test has been used to imply live compatibility.

**Evidence for review** — Trace each original requirement to observed acceptance results.

## Step 83 · Audit architecture conformance

**Owner** — Solution Architect

Compare the running request path with the approved diagrams and five architecture decisions. Check where validation actually happens, which component owns state and whether retries obey policy. For each deviation, fix the implementation or update the decision record with the reason, consequences and new evidence.

**Evidence for review** — Compare implemented boundaries with decisions and explain deviations.

## Step 84 · Triage defects and technical debt

**Owner** — Engineering Lead

Describe how to reproduce each issue, who is affected and whether a safe workaround exists. Prioritize by impact and likelihood. Assign an owner and resolution milestone. Keep defects that violate mandatory requirements visible as release blockers until a successful retest closes them.

**Evidence for review** — Record severity, ownership, release impact and resolution plan.

## Step 85 · Optimize performance, reliability and cost

**Owner** — Developer

Use measurements to identify the largest bottleneck or source of unnecessary spend. Change one variable, replay the same workload and compare quality, cost and latency. For example, caching may reduce inference calls while increasing stale results. Keep the change only if it preserves required behavior.

**Evidence for review** — Compare before and after measurements and rerun regressions.

## Step 86 · Assess release readiness

**Owner** — Critic

Review unresolved defects, test coverage, rollback readiness and outstanding environment checks. Give a verdict for a specific revision and release scope. Describe residual risks and the evidence needed to close any blockers. A local qualification can permit local packaging while a public deployment remains unverified.

**Evidence for review** — Record a verdict, blocking findings, residual risks and limits of qualification.

# Phase 13 · Packaging, deployment and release


Deliver a reproducible artifact and verify exactly what reached the authorized destination.

## Step 87 · Build installation and bootstrap paths

**Owner** — DevOps Engineer

Create a bootstrap path that checks the operating system, toolchain, available storage and required configuration before making changes. Exercise it on a clean host and repeat it on an initialized one. Explain how an interrupted setup resumes without overwriting existing settings or user data.

**Evidence for review** — Show repeatable setup with prerequisites and safe failure behavior.

## Step 88 · Configure CI and delivery automation

**Owner** — DevOps Engineer

Configure checks for the relevant branch and release events. Give build jobs only the permissions they need and isolate publication credentials from untrusted changes. Verify that a failing check prevents the intended release path and confirm that the recorded CI result belongs to the revision being shipped.

**Evidence for review** — Verify checks, permissions and release conditions on the intended revision.

## Step 89 · Produce versioned packages

**Owner** — DevOps Engineer

Build the artifact from an identified source revision with recorded dependency versions. Inspect the archive for missing runtime files, accidentally included secrets and private fixtures. Record its version, target platform, filename and checksum so a recipient can verify which artifact was tested.

**Evidence for review** — Link artifacts and integrity records to a source revision.

## Step 90 · Verify installation, upgrade and rollback

**Owner** — QA Engineer

Install the actual package in a clean environment, then upgrade a separate installation containing representative data. Exercise a critical journey after both operations. Test rollback or the documented recovery alternative and compare saved data before and after. Identify any format change that prevents a direct downgrade.

**Evidence for review** — Record clean and existing installation results including data preservation.

## Step 91 · Finalize documentation, release notes and authorized publication

**Owner** — Technical Writer

Follow the published quick start using only the distributed files. Write release notes covering user-visible changes, known limitations, upgrade instructions and recovery. Obtain the package review and run the smoke check before authorized publication. Confirm destination, visibility and version afterward. For local delivery, record the artifact path and explicitly state that publication did not occur.

**Evidence for review** — Verify instructions and record delivery destination, version and actual publication status.

# Phase 14 · Production operations


Establish observable service behavior and a recovery procedure. Distinguish actual observations from planned monitoring.

## Step 92 · Establish monitoring and alerts

**Owner** — Operations Analyst

Choose a user-visible failure such as repeated briefing generation errors. Define an alert threshold, observation interval, recipient and response procedure. Send an authorized synthetic signal through the test path and verify that the intended operator can locate the affected run without exposing private content.

**Evidence for review** — Verify a test signal reaches the intended response path.

## Step 93 · Monitor usage, performance, quality and costs

**Owner** — Operations Analyst

Define the reporting window and compare successful journeys, failure rates, latency, output quality and spend with the original targets. Use the number of successful tasks as a cost denominator and report missing data. State the exact interval observed and identify who owns monitoring after the session ends.

**Evidence for review** — Record observation window, actual metrics, thresholds and deviations.

## Step 94 · Manage incidents, backups and disaster recovery

**Owner** — DevOps Engineer

Write a runbook for containment, diagnosis, restoration and verification. Restore a backup into an isolated environment and check record consistency, access controls and critical workflows. Compare elapsed recovery time and lost changes with the agreed objectives. Record any dependency that prevented a complete restore.

**Evidence for review** — Exercise response and restoration against recovery objectives.

## Step 95 · Maintain dependencies and security updates

**Owner** — DevOps Engineer

Inventory runtime dependencies, models, images and tool versions. Assign responsibility for reviewing updates and define when urgent fixes need an accelerated path. Test a candidate update in isolation, compare behavior and cost with the current version and retain a known working rollback option.

**Evidence for review** — Record inventory, patch cadence, validation and rollback ownership.

# Phase 15 · Continuous improvement and product evolution


Use observations to decide what to improve, when to restart development and how to retire a capability responsibly.

## Step 96 · Collect feedback and telemetry

**Owner** — Researcher

Collect only feedback and usage signals authorized for the stated purpose. Explain how people can opt out, what is retained and how identifiers are removed. Combine direct reports with observed behavior where available. Keep synthetic evaluations separate and document whose experiences the sample may miss.

**Evidence for review** — Document consent, data minimization, sampling limits and observed feedback.

## Step 97 · Analyze failures and unmet needs

**Owner** — Operations Analyst

Group reports by the user outcome that failed, then compare frequency, severity and affected audiences. Investigate a representative trace before assuming the cause. For example, abandoned briefings may reflect missing sources or slow generation. Identify the smallest experiment that would distinguish those explanations.

**Evidence for review** — Rank evidence-backed opportunities by impact and uncertainty.

## Step 98 · Propose and critique the next release

**Owner** — Product Manager

Turn the highest-priority opportunity into a proposed change with a measurable target, cost estimate and potential regression. Ask the critic to compare it with a smaller fix and the option to leave behavior unchanged. Record the decision, unresolved objections and the evidence that would justify revisiting it.

**Evidence for review** — Link prioritized changes to evidence, reviewer objections and success measures.

## Step 99 · Re-enter development for approved changes

**Owner** — Product Director

Identify the earliest decision invalidated by the approved change. A new audience may require revisiting requirements, while a changed product purpose may require discovery. Close or preserve the current cycle, then use the runner's `reopen` command with a reason. Store new evidence in a fresh version directory and verify the next session sees the intended phase.

**Evidence for review** — Preserve prior evidence and identify approved scope and restart point.

## Step 100 · Manage deprecation, migration and retirement

**Owner** — Product Director

Define the conditions for retiring a feature or product and identify users, integrations and stored data affected. Plan notice, export, migration validation, retention, service shutdown and recovery before any irreversible step. For an active product, record the plan only. Verify explicit authority separately before executing retirement or deleting data.

**Evidence for review** — Record lifecycle triggers, notice, export, retention and rollback plans. Require explicit authority for execution.
