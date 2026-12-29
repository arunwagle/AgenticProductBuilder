# On-demand cloud builds

Use the active Codex Cloud task as the development agent. A laptop, local daemon, Slack connection and separately hosted worker are unnecessary for a cloud-only job. Verify that the task is actually running in Cloud before reporting it. A local chat cannot move itself by changing a mode field.

## Start

1. Read the skill and its bundled references from the checked out AgenticProductBuilder repository. If another product repository is available, use that as the target. Check that the project and required inputs are accessible from this environment. Never assume local folders, databases, keys or connectors are present.
2. Keep a synthetic trial isolated. Use a private product repository or authorized durable storage for real work. Never store private project state in the public builder. For ongoing work, ensure the target branch has the checkpoint, sanitized evidence, delivery ledger, source, tests and dependency versions together. Exclude the lock file and private materials.
3. Use the runner and the same quality gates as a local build. Continue while useful work is available. Respect the user's cost limits and any workspace limits. Use deterministic tests and local fixtures for offline workflows. Do not enable paid usage, create external resources or add new credentials for a trial.

## Pause and resume

For a decision, save the question and complete independent tasks. Persist the product files and checkpoint together before yielding. Review staged files for private content. Push to the designated private branch only with authority. Otherwise preserve the task changes and identify any outstanding durability limitation. Report the verified revision or actual output location. Do not claim a task workspace is permanent storage.

Return the question in the same cloud chat. The user's next message can continue there. For a fresh task, retrieve the recorded project revision and exact builder version, inspect the checkpoint and revalidate evidence before resuming. Never automatically retry an ambiguous external action. Keep one writer per product.

## Cost and availability

Prefer one task per active build with follow-ups in the same conversation. No idle polling or always-on VM. A task may stop at a decision or usage limit. Use [Codex Cloud](https://learn.chatgpt.com/docs/cloud) for runtime availability and inspect the account's current usage terms. Product API usage, if requested, is separate from the cloud development task.

The optional GitHub workflow exercises a synthetic checkpoint transfer across two machines. It has read-only repository permissions, accepts no product inputs and does not run an LLM. It is a recovery check only.
