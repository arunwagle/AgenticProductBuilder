# Phase 15 · Continuous improvement and product evolution

[← Production operations](14-production-operations.md) · [All 15 phases](README.md)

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

[← Production operations](14-production-operations.md) · [All 15 phases](README.md)
