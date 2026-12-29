# Phase 2 · Product initialization

[← Discovery](01-discovery.md) · [All 15 phases](README.md) · [Requirements →](03-requirements.md)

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

[← Discovery](01-discovery.md) · [All 15 phases](README.md) · [Requirements →](03-requirements.md)
