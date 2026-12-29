# Phase 5 · Agentic architecture and design

[← Product planning](04-product-planning.md) · [All 15 phases](README.md) · [Architecture critique →](06-architecture-critique.md)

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

[← Product planning](04-product-planning.md) · [All 15 phases](README.md) · [Architecture critique →](06-architecture-critique.md)
