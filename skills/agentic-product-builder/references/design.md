# Architecture review

Compare at least two plausible end-to-end approaches using the same journey, constraints and failure scenario. Include the simplest viable baseline. Establish hard disqualifiers first. Rank survivors on user value, reliability, privacy, latency, spend, operating complexity and reversibility as relevant. State which criteria dominate and why. Mark unknowns and test the assumption most likely to reverse the choice.

Run a separate critic pass against the brief, candidate contracts and evidence, withholding the preferred answer where possible. Use an independent reviewer when available and authorized, otherwise label it self-review. For each option give its strongest case, a concrete failure trace, severity, mitigation, residual risk and a test. Reject hard violations. Choose, revise or combine candidates and record the deciding evidence, dissent and what would reopen the decision. Revisit after the first real journey.

## Five decisions

For each record context, selected mechanism, rejected alternative, tradeoff, enforcement location, linked R IDs and falsifying test. A simple product can explicitly omit a mechanism with reasons.

| Factor | Questions the design must answer |
| --- | --- |
| Reasoning and execution | What needs judgment? What evidence supports it? Which typed proposal passes through validation before code acts? What if the proposal is invalid? |
| Specialist delegation | Who owns intent and the final result? What scoped inputs, tools, result schema, deadline and return path does each specialist get? |
| Bounded autonomy | Which identity, audience, actions, time, tokens, money and retries are allowed? Where does code deny excess, request an exception or cancel? |
| Governed memory | What is authoritative, derived or ephemeral? Define provenance, consent, isolation, correction, retention, deletion and conflict handling. |
| Durable execution | What survives a crash? Define checkpoints, idempotency keys, reconciliation after ambiguous effects, retry limits, compensation and resume. |

## Choose per capability

- Fixed sequence or known rule → deterministic pipeline. Use a single model call with validated output for one ambiguous transformation.
- Distinct intents → router with an uncertainty path. Variable next step based on observations → bounded plan, act, observe loop with an explicit finish condition.
- Several specialties sharing one goal → coordinator calling scoped tools. Use handoff only for a real ownership transfer with cancellation and return semantics.
- Independent evidence → parallel collection with a deterministic merge, deadline and partial-result rule. Evidence-dependent answers → retrieve permission-filtered sources and preserve citations.
- Subjective quality → generator and critic with a rubric, revision cap and fallback. Runtime policy and validation retain veto power.
- Long or costly effects → durable workflow. Prefer a local checkpoint for simple jobs. Add services only where failure evidence warrants them.

Draw the user, decision owner, tools, policy checks, stores, failure and recovery paths in Mermaid or another editable format. Specify request, result, error and version boundaries. Distinguish development roles from agents shipped in the product.

## Additional interfaces

Keep domain operations behind a shared contract. For each requested web, mobile, TV or other surface, identify an available specialist skill by capability, give it the same versioned fixtures and scoped deliverables, and integrate its output. If absent, implement directly with the target toolchain where feasible. Track authentication, privacy, navigation, accessibility, offline behavior, device tests and release evidence per surface. Test keyboard and responsive layouts on web, touch and lifecycle on mobile, focus and remote navigation on TV. Avoid speculative clients.
