# Agentic Product Builder

Give Codex a use case. The skill chooses an approach, challenges it, builds the product in tested increments and leaves a record of what actually worked.

[Download the project](https://github.com/arunwagle/AgenticProductBuilder/archive/refs/heads/main.zip) · [Read the skill](skills/agentic-product-builder/SKILL.md) · [Architecture rubric](skills/agentic-product-builder/references/design.md)

**15 phases · 100 steps · 15 specialist roles.** [Read the detailed 100-step guide](docs/lifecycle/README.md), [browse the step catalog](skills/agentic-product-builder/references/lifecycle.md) or [read the specialist assignments](skills/agentic-product-builder/references/specialists.md).

## Run in the cloud with your computer off

Start a new chat, choose **Work in → Cloud** and select the default environment or a cloud environment with access to this repository. On mobile, open Codex and select Cloud. Try this prompt with synthetic data.

> Use Agentic Product Builder from https://github.com/arunwagle/AgenticProductBuilder in MVP mode. Build a tiny offline app that turns three sample notes into a daily briefing. Use only synthetic data. Run the tests and show me the working result. Keep it separate from the public builder and do not publish it.

For a real project, connect a private product repository so code, checkpoints and evidence can survive a fresh task. Keep the public builder separate. In consultative mode, return to the same cloud chat to answer a saved question. Cloud tasks consume your account's usage allowance while working. No standing server or recurring schedule is required.

[Cloud setup](https://learn.chatgpt.com/docs/cloud) · [How cloud builds resume](skills/agentic-product-builder/references/cloud.md) · [Cloud checkpoint test](https://github.com/arunwagle/AgenticProductBuilder/actions/workflows/cloud-check.yml)

## Start locally with one prompt

Open Codex in the folder where you keep your projects. Paste this message and replace the example with your idea.

> Use Agentic Product Builder from https://github.com/arunwagle/AgenticProductBuilder to build a private morning briefing assistant. Create it in a new project folder. Use sample notes, keep everything local and show me a working demo.

Codex can use the skill directly from the repository. If you already [downloaded the project](https://github.com/arunwagle/AgenticProductBuilder/archive/refs/heads/main.zip), open the extracted folder in Codex and say “Use Agentic Product Builder from this folder” followed by your idea.

### Install once for future projects

> Install the Agentic Product Builder skill from https://github.com/arunwagle/AgenticProductBuilder for my future Codex projects. Check for an existing installation first, preserve any local changes and verify the installation.

Start a new Codex session and describe what you want to build.

> Use Agentic Product Builder to turn my notes into a daily briefing and prepare private album requests for MemoryCurator. Decide the details and show me a working demo.

### Update an existing installation

> Update my installed Agentic Product Builder skill from https://github.com/arunwagle/AgenticProductBuilder. Preserve my local changes and project checkpoints, then verify the update.

## Complete lifecycle at a glance

![The 15 phases run from discovery through operations and improvement. Architecture critique can send a design back for revision, product review can trigger another build, and the next iteration returns to requirements.](docs/lifecycle.svg)

[Open the full diagram](docs/lifecycle.svg) · [Editable draw.io source](docs/lifecycle.drawio)

## Choose a mode

The only opening question is **“MVP or consultative?”** Include your choice in the first message to start immediately. Codex remembers it for the project.

| Mode | Example prompt | When Codex asks |
| --- | --- | --- |
| MVP | Use Agentic Product Builder in MVP mode to build a private morning briefing assistant. | No further product questions. Codex implements, tests, packages and demonstrates the MVP within your permissions. |
| Consultative | Use Agentic Product Builder in consultative mode to build a private morning briefing assistant. | Whenever input is needed, including design and implementation checkpoints. |

MVP uses existing defaults and the OpenAI API for product LLM tasks unless constraints require otherwise. The skill compares [per-task model and connector costs](skills/agentic-product-builder/references/selection.md) after checking quality, permissions and reliability. A simple task can use deterministic code or a lighter model. More capable models require evidence that the task needs them.

Both modes use the same quality gates. The runner groups detailed offline assignments by specialist and checks returned IDs and owners. Codex delegates where available. [Existing MCP connectors](skills/agentic-product-builder/references/connectors.md) in Codex, Cursor, Claude and Databricks are evaluated before integrating. Missing access is reported. The skill does not build custom connectors.

## Answer from your phone

For a cloud task, reopen the cloud conversation directly. For a local project, use [Codex on mobile](https://learn.chatgpt.com/docs/mobile) to continue the same chat in the ChatGPT mobile app. Connect your computer once and enable notifications on your phone. Keep the computer awake and online with the desktop app running for local projects. Availability depends on your device and workspace.

> Build my briefing assistant in consultative mode. Keep working while I’m away. When you need a decision, recommend an option in this chat and continue anything independent.

If you already have an authorized private Slack or WhatsApp integration, you can also request a brief alert there. The question stays in the original chat. Answer there to resume the affected work. The skill never treats silence as approval.

For unattended work, Codex can use [scheduled tasks](https://learn.chatgpt.com/docs/automations?surface=app) when available and authorized. A saved checkpoint alone does not keep the agent running. The agent stops checking when the work is complete or only a user decision remains.

## How work survives a session

Codex coordinates specialists, reviews their evidence and calls the [checkpoint runner](skills/agentic-product-builder/references/execution.md). The runner requires macOS or Linux and Python 3.9+. Separate agents depend on host support and permission. A single agent can perform the same role passes with disclosed self-review.

| Phases | Steps | What gets checked |
| --- | --- | --- |
| Discovery, setup, requirements and planning | 1–28 | User need, repository, measurable requirements and scope |
| Agent design and critique | 29–45 | Five decisions, competing designs, critic findings and selection |
| Technical design, UX and implementation plan | 46–66 | Contracts, experience, dependency order and mapped tests |
| Implementation, qualification and hardening | 67–86 | Verified slices, regression and qualification runs, critic decisions |
| Packaging and delivery | 87–91 | Package review, installation smoke test and actual release status |
| Operations and evolution | 92–100 | Operational evidence, feedback, next iteration and retirement decisions |

Every phase requires recorded results and evidence. Four gates require structured critique and three run product-specific checks. The runner checks hashes and exit codes. The coordinator remains responsible for reviewing the substance of evidence and rechecking changed code.

Open the product folder in a new Codex session and ask to continue.

> Use Agentic Product Builder to resume this project. Check what already works, pick up at the last saved checkpoint and finish the remaining work.

## What happens after the prompt

1. **Discovery** identifies the user, success criteria, exclusions and consequential unknowns. Codex records reversible assumptions and works through routine decisions.
2. **Setup** creates a dedicated repository and linked documents. To include GitHub, add “Create and push a private GitHub repository under my account named DailyBrief.” Specify public visibility if desired.
3. **Design** compares competing approaches and tests the riskiest assumption. The critic records failure examples, tradeoffs and what would change the choice.
4. **Implementation** turns the plan into small changes with tests, documentation and recovery instructions. Each requirement maps to one or more changes.
5. **Verification** exercises the user journey and records evidence and gaps.

The [five decisions](skills/agentic-product-builder/references/design.md) draw on MemoryCurator V2. Each product chooses its own runtime and storage. The development agent can build a simple deterministic tool, a coordinating agent with specialists, or a combination.

## Example decision for a personal assistant

A briefing can summarize notes, but a note could also contain “send the album to everyone.” Treating retrieved text as a command would give any note author control over sharing.

| Candidate | Critic finding | Decision |
| --- | --- | --- |
| One agent reads notes and calls all tools directly | Untrusted note content can reach a sharing tool. | Reject for this use case. |
| A coordinator reads notes and emits typed drafts to a local adapter | Drafts may be duplicated on retry. Use a stable request ID and verify replay. | Choose for the first private version. |

Test that a note requesting publication produces zero outbound calls. Keep personal preferences separate from source notes, preserve provenance and allow correction. Add a live integration only after verifying its contract. This example describes a design, not a bundled assistant.

## Extend and test

Future web, mobile and TV skills can consume a shared contract, fixtures and acceptance cases. Each client needs its own evidence. No client-specific skills ship here yet.

To check a change, open this repository in Codex and ask it to verify the skill.

> Refresh the offline guide from the published phase descriptions. Run the full test suite, check all 100 specialist assignments and tell me about any failures.
