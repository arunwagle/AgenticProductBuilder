# Phase 4 · Product planning

[← Requirements](03-requirements.md) · [All 15 phases](README.md) · [Agentic design →](05-agentic-design.md)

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

[← Requirements](03-requirements.md) · [All 15 phases](README.md) · [Agentic design →](05-agentic-design.md)
