# Phase 7 · Technical system design

[← Architecture critique](06-architecture-critique.md) · [All 15 phases](README.md) · [Experience design →](08-experience-design.md)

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

[← Architecture critique](06-architecture-critique.md) · [All 15 phases](README.md) · [Experience design →](08-experience-design.md)
