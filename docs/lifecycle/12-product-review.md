# Phase 12 · Product review and hardening

[← Testing and evaluation](11-testing-and-evaluation.md) · [All 15 phases](README.md) · [Packaging and release →](13-packaging-and-release.md)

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

[← Testing and evaluation](11-testing-and-evaluation.md) · [All 15 phases](README.md) · [Packaging and release →](13-packaging-and-release.md)
