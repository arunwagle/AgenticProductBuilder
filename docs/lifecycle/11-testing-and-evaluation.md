# Phase 11 · Testing and evaluation

[← Implementation](10-implementation.md) · [All 15 phases](README.md) · [Product review →](12-product-review.md)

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

[← Implementation](10-implementation.md) · [All 15 phases](README.md) · [Product review →](12-product-review.md)
