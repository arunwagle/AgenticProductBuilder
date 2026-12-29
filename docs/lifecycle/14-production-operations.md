# Phase 14 · Production operations

[← Packaging and release](13-packaging-and-release.md) · [All 15 phases](README.md) · [Product evolution →](15-product-evolution.md)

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

[← Packaging and release](13-packaging-and-release.md) · [All 15 phases](README.md) · [Product evolution →](15-product-evolution.md)
