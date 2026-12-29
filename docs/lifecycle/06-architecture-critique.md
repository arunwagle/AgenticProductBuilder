# Phase 6 · Architecture critique and selection

[← Agentic design](05-agentic-design.md) · [All 15 phases](README.md) · [Technical design →](07-technical-design.md)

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

[← Agentic design](05-agentic-design.md) · [All 15 phases](README.md) · [Technical design →](07-technical-design.md)
