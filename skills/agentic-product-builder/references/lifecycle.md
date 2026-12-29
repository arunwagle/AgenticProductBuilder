# Product lifecycle

[Detailed guide to all 100 steps](https://github.com/arunwagle/AgenticProductBuilder/blob/main/docs/lifecycle/README.md)

Use the step numbers as stable identifiers. Each primary owner coordinates contributors and returns evidence for review. Distinguish plans, observed results and outstanding work.

## 1. Product ideation and discovery

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 1 | Product Director | Capture the use case | Brief preserves the requested outcome, inputs and constraints |
| 2 | Business Analyst | Identify the problem | Describe the current workaround, friction and impact |
| 3 | Researcher | Identify users and personas | Distinguish users, affected people and their needs |
| 4 | Researcher | Discover adjacent use cases | Separate requested scenarios from optional ideas |
| 5 | Researcher | Research products and alternatives | Compare current practice and available options using dated evidence or flag unknowns |
| 6 | Product Manager | Identify differentiators | Tie each proposed advantage to an unmet user need |
| 7 | Product Director | Define vision and success | Specify a measurable outcome, baseline or measurement plan, target and time window |

## 2. Product initialization

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 8 | Product Manager | Choose name and description | Record a distinct name and one-sentence value proposition |
| 9 | DevOps Engineer | Create or connect the GitHub repository | Verify owner, visibility and remote against authorization, or document local-only scope |
| 10 | Engineering Lead | Establish repository conventions | Identify source, tests, docs, ownership and branch policy |
| 11 | DevOps Engineer | Initialize the development environment | Record runnable bootstrap commands and dependency versions |
| 12 | Technical Writer | Create the documentation index | Link decision, planning and verification records from the README |
| 13 | Engineering Lead | Define coding and agent instructions | Record change boundaries, formatting, checks and escalation rules |

## 3. Requirements engineering

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 14 | Business Analyst | Specify functional requirements | Assign stable IDs to observable behaviors |
| 15 | Solution Architect | Specify non-functional requirements | Set measurable thresholds and test conditions |
| 16 | UX Designer | Map journeys and workflows | Trace actors from entry to success, failure and recovery |
| 17 | Business Analyst | Define rules and constraints | Give examples for boundaries, conflicting rules and exceptions |
| 18 | Solution Architect | Specify data and integration needs | List sources, owners, formats, permissions and availability assumptions |
| 19 | Security Reviewer | Identify security, privacy and compliance obligations | Map sensitive flows to controls and flag unresolved obligations |
| 20 | QA Engineer | Write acceptance cases | Link each requirement to expected results including edge and denial cases |
| 21 | Product Manager | Prioritize and bound the MVP | Separate essential capabilities, later work and exclusions with rationale |

## 4. Product planning

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 22 | Product Manager | Decompose capabilities into features | Map each feature to a requirement and user outcome |
| 23 | Engineering Lead | Identify capability dependencies | Show ordering, external prerequisites and potential blockers |
| 24 | Product Manager | Define releases and milestones | Give each milestone a deliverable and exit criteria |
| 25 | Product Director | Order implementation priorities | Explain sequencing by value, risk and dependencies |
| 26 | DevOps Engineer | Estimate effort and operating cost | Show workload assumptions, build effort, infrastructure and usage ranges |
| 27 | Solution Architect | Assess technical risks | Record impact, likelihood, mitigation, trigger and owner |
| 28 | Product Manager | Publish the roadmap and backlog | Link prioritized work to milestones and requirements |

## 5. Agentic architecture and design

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 29 | AI Architect | Identify judgment tasks | For each ambiguous decision name the evidence and expected benefit |
| 30 | AI Architect | Separate reasoning from execution | Show where deterministic validation precedes effects |
| 31 | AI Architect | Identify coordinators and specialists | Assign accountability for decisions and final results |
| 32 | AI Architect | Select agentic patterns | Justify each pattern against a simpler baseline |
| 33 | Security Reviewer | Bound agent responsibilities | Map least privileges, budgets and prohibited actions to roles |
| 34 | AI Architect | Define tools, skills and integrations | Specify allowed inputs, outputs, side effects and failure modes |
| 35 | AI Architect | Define delegation contracts | Specify message schemas, deadlines, cancellation and return of control |
| 36 | Solution Architect | Apply the five architecture factors | Record reasoning, delegation, autonomy, memory and durability decisions with tests |
| 37 | AI Architect | Choose models and inference strategy | Compare quality, latency, privacy, spend and fallback behavior |
| 38 | QA Engineer | Define evaluation and stopping rules | Set observable success criteria, retry caps and safe failure outcomes |

## 6. Architecture critique and selection

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 39 | Solution Architect | Develop competing designs | Describe two viable candidates for the same journey including a simple baseline |
| 40 | Business Analyst | Evaluate designs consistently | Apply shared constraints and justified weights to all candidates |
| 41 | Critic | Challenge each architecture independently | Record review provenance, strongest case, counterexample and severity per option |
| 42 | Security Reviewer | Identify failure modes and hidden assumptions | Trace plausible failures through controls and residual risks |
| 43 | Developer | Probe technical feasibility | Capture reproducible experiments, results and unsupported assumptions |
| 44 | Solution Architect | Compare tradeoffs | Explain cost, scaling, maintenance and reliability under the same workload |
| 45 | Product Director | Select and record the architecture | Resolve material objections and document rationale, dissent and reconsideration triggers |

## 7. Technical system design

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 46 | Solution Architect | Select the technology stack | Record compatibility, maintenance, license and platform constraints |
| 47 | Solution Architect | Define components and service boundaries | Show responsibility, dependency direction and state ownership |
| 48 | Solution Architect | Design application and deployment topology | Diagram request paths, runtime placement and trust boundaries |
| 49 | Developer | Design data models | Specify entities, relationships, invariants and migration strategy |
| 50 | Developer | Define APIs, events and contracts | Provide versioned success and error examples with compatibility rules |
| 51 | Security Reviewer | Design access and secret management | Trace authentication, authorization, rotation, revocation and denial paths |
| 52 | Engineering Lead | Design failure recovery | Define timeout, retry, idempotency and reconciliation policies |
| 53 | Operations Analyst | Plan logs, metrics and traces | Connect sanitized signals to failure detection and diagnostics |
| 54 | DevOps Engineer | Size infrastructure | Document capacity assumptions, quotas and supported deployment targets |

## 8. User experience and interface design

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 55 | UX Designer | Identify interaction channels | Map requested surfaces to users and environments |
| 56 | UX Designer | Design navigation and information hierarchy | Show entry points, discoverability and return paths |
| 57 | UX Designer | Design primary journeys | Walk through a representative task on each supported surface |
| 58 | UX Designer | Prototype the experience | Provide inspectable wireframes, interaction samples or CLI transcripts |
| 59 | UX Designer | Define design and accessibility standards | Document reusable conventions and applicable accessibility checks |
| 60 | UX Designer | Design alternate states | Show loading, empty, error and recovery behavior with next actions |

## 9. Detailed implementation planning

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 61 | Engineering Lead | Break releases into implementation phases | Map each phase to a demonstrable increment |
| 62 | Engineering Lead | Define commit-sized tasks | Give each slice a stable ID, scope and expected change |
| 63 | Engineering Lead | Construct the dependency graph | Confirm all dependencies exist and order is acyclic |
| 64 | Business Analyst | Map tasks to requirements and acceptance cases | Check traceability in both directions |
| 65 | Developer | Identify affected files, interfaces and tests | List concrete change targets and focused checks per slice |
| 66 | QA Engineer | Define checkpoints and completion gates | Record required proof, rollback and restart point per increment |

## 10. Agentic implementation

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 67 | Engineering Lead | Establish the baseline | Record starting revision, environment, regression results and existing failures |
| 68 | Developer | Implement foundational components | Demonstrate startup and core contracts with focused tests |
| 69 | Developer | Implement domain logic | Exercise real business rules with positive and negative fixtures |
| 70 | AI Architect | Implement agents, tools, skills and memory | Demonstrate scoped execution, validated results and state handling |
| 71 | Developer | Integrate services and interfaces | Run the primary journey and distinguish live dependencies from substitutes |
| 72 | Critic | Review code and drive refactoring | Record findings, fixes and regression results for changed paths |
| 73 | Technical Writer | Synchronize documentation after each increment | Match diagrams, usage, ledger and evidence to actual implementation |

## 11. Testing and evaluation

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 74 | QA Engineer | Run unit tests | Record results for core rules and boundary cases |
| 75 | QA Engineer | Run integration tests | Verify cross-component contracts and error propagation |
| 76 | QA Engineer | Run end-to-end journeys | Assert observable outputs and side effects from a clean starting state |
| 77 | QA Engineer | Run regression and compatibility checks | Compare with the baseline per supported environment and disclose skips |
| 78 | QA Engineer | Measure performance and scalability | Compare latency, throughput and resource consumption with workload targets |
| 79 | Security Reviewer | Test security and privacy | Verify denied access, isolation, redaction and retention controls |
| 80 | QA Engineer | Evaluate agent behavior | Measure grounding, tool use, memory, quality, budget and termination on representative and hostile inputs |
| 81 | QA Engineer | Exercise interruption and recovery | Inject failures and verify restart, reconciliation and duplicate prevention |

## 12. Product review and hardening

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 82 | Business Analyst | Audit requirements coverage | Trace each original requirement to observed acceptance results |
| 83 | Solution Architect | Audit architecture conformance | Compare implemented boundaries with decisions and explain deviations |
| 84 | Engineering Lead | Triage defects and technical debt | Record severity, ownership, release impact and resolution plan |
| 85 | Developer | Optimize performance, reliability and cost | Compare before and after measurements and rerun regressions |
| 86 | Critic | Assess release readiness | Record a verdict, blocking findings, residual risks and limits of qualification |

## 13. Packaging, deployment and release

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 87 | DevOps Engineer | Build installation and bootstrap paths | Show repeatable setup with prerequisites and safe failure behavior |
| 88 | DevOps Engineer | Configure CI and delivery automation | Verify checks, permissions and release conditions on the intended revision |
| 89 | DevOps Engineer | Produce versioned packages | Link artifacts and integrity records to a source revision |
| 90 | QA Engineer | Verify installation, upgrade and rollback | Record clean and existing installation results including data preservation |
| 91 | Technical Writer | Finalize documentation, release notes and authorized publication | Verify instructions and record delivery destination, version and actual publication status |

## 14. Production operations

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 92 | Operations Analyst | Establish monitoring and alerts | Verify a test signal reaches the intended response path |
| 93 | Operations Analyst | Monitor usage, performance, quality and costs | Record observation window, actual metrics, thresholds and deviations |
| 94 | DevOps Engineer | Manage incidents, backups and disaster recovery | Exercise response and restoration against recovery objectives |
| 95 | DevOps Engineer | Maintain dependencies and security updates | Record inventory, patch cadence, validation and rollback ownership |

## 15. Continuous improvement and product evolution

| Step | Owner | Action | Evidence or pass criterion |
| --- | --- | --- | --- |
| 96 | Researcher | Collect feedback and telemetry | Document consent, data minimization, sampling limits and observed feedback |
| 97 | Operations Analyst | Analyze failures and unmet needs | Rank evidence-backed opportunities by impact and uncertainty |
| 98 | Product Manager | Propose and critique the next release | Link prioritized changes to evidence, reviewer objections and success measures |
| 99 | Product Director | Re-enter development for approved changes | Preserve prior evidence and identify approved scope and restart point |
| 100 | Product Director | Manage deprecation, migration and retirement | Record lifecycle triggers, notice, export, retention and rollback plans. Require explicit authority for execution |
