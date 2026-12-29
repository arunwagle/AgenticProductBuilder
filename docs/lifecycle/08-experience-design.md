# Phase 8 · User experience and interface design

[← Technical design](07-technical-design.md) · [All 15 phases](README.md) · [Implementation plan →](09-implementation-plan.md)

Show how the same product contract appears on each requested interface. Save examples that reviewers can inspect.

## Step 55 · Identify interaction channels

**Owner** — UX Designer

Map each requested channel to a task and operating environment. A phone user might capture a note, while a TV user browses an album with a remote. Account for input method, screen size, privacy and connectivity. Limit the initial build to the channels included in the release scope.

**Evidence for review** — Map requested surfaces to users and environments.

## Step 56 · Design navigation and information hierarchy

**Owner** — UX Designer

Arrange actions and information by what the user needs to do most often. Show entry, current state, location of saved results and the route back after inspecting details. For a CLI, apply the same logic to command names, help text, output paths and follow-up commands.

**Evidence for review** — Show entry points, discoverability and return paths.

## Step 57 · Design primary journeys

**Owner** — UX Designer

Walk through the most important task from entry to confirmation on each supported surface. Specify what the user sees before any consequential action and how to cancel or correct it. Verify that equivalent actions share the same meaning across clients even when navigation differs.

**Evidence for review** — Walk through a representative task on each supported surface.

## Step 58 · Prototype the experience

**Owner** — UX Designer

Create the smallest inspectable example that resolves uncertainty about the interaction. A wireframe can test navigation, a CLI transcript can test discoverability and a chat example can show how ambiguity is handled. Label simulated responses so a prototype cannot be mistaken for working integration evidence.

**Evidence for review** — Provide inspectable wireframes, interaction samples or CLI transcripts.

## Step 59 · Define design and accessibility standards

**Owner** — UX Designer

Define shared terminology, spacing, contrast, focus behavior and feedback conventions as applicable. Check keyboard access on the web, touch targets on mobile and remote navigation on TV. For text interfaces, provide meaningful exit codes and avoid conveying status through color alone.

**Evidence for review** — Document reusable conventions and applicable accessibility checks.

## Step 60 · Design alternate states

**Owner** — UX Designer

Describe what the user sees while waiting, when no data is available, when a source fails and after a cancellation. Offer one clear next action for each state. Distinguish an empty result from an unavailable source so users know whether retrying could change the outcome.

**Evidence for review** — Show loading, empty, error and recovery behavior with next actions.

[← Technical design](07-technical-design.md) · [All 15 phases](README.md) · [Implementation plan →](09-implementation-plan.md)
