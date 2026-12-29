# Phase 3 · Requirements engineering

[← Project setup](02-project-setup.md) · [All 15 phases](README.md) · [Product planning →](04-product-planning.md)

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

[← Project setup](02-project-setup.md) · [All 15 phases](README.md) · [Product planning →](04-product-planning.md)
