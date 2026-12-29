# Repository and proof

For GitHub use the authorized account and requested visibility. Check identity with `gh api user --jq .login`, then inspect the destination and local remotes. For an authorized new remote, run `gh repo create OWNER/NAME --private --source=. --remote=origin` from the product root. Substitute --public only when explicitly authorized. If the name exists, verify it is the intended project before linking. After an ambiguous failure inspect remote state before retrying. Keep working locally if blocked. Create a GitHub Projects board only when requested, using the same slice IDs and status as the plan.

Before pushing, inspect tracked content and history for secrets, private inputs, unlicensed assets and unintended files. Verify remote and branch. Push the scoped branch with `git push -u origin HEAD` when authorized. Check remote SHA and CI results. Respect protected branches and distinguish pending CI from a pass. Never force push or publish a release without authority.

## Delivery ledger

Replace the empty arrays with actual IDs. Example for a single requirement and a verified slice follows.

```json
{
  "requirements": ["R1"],
  "slices": [
    {"id":"C1","needs":[],"covers":["R1"],"tests":["tests/test_app.py"],"status":"verified","proof":"docs/verification.md"}
  ]
}
```

Order dependencies first. Use planned, active, blocked or verified. Set proof only for verified slices and identify the corresponding result by slice ID inside that file. Use repository-relative test file paths. For manual device checks include the procedure file and record the actual result separately. Run check at handoff. Exit 0 means structurally complete, 1 means invalid, 2 means unfinished. The checker never executes project commands. For legacy layouts adapt the record location with --ledger or perform equivalent checks directly.
