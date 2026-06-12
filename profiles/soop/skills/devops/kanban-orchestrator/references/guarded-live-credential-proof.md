# Guarded live credential proof after fake-first Stage 0

Use this when a credential-dependent local product has completed a fake/synthetic Stage 0 and the user says to continue into real credentials.

## Pattern

Keep the work on the same product board unless ownership/release cadence has diverged. Add a Stage 1 plan artifact in the project root, then create a dependency chain rather than a parallel free-for-all.

Recommended graph:

1. **Live-safe preflight / config probe** — builder
   - Run the existing validation suite first.
   - Verify credential presence only; never print or read values into logs.
   - Check non-secret config needed for the live client, such as organization id or endpoint.
   - Check SDK/import/readiness without making unnecessary live calls.
   - If config is missing, block with the exact non-secret requirement.

2. **Live no-secret smoke** — builder, parent: preflight
   - Prove the live client can authenticate and find/fetch the intended entries internally.
   - Report key names, presence/status, and optional irreversible fingerprints only.
   - Do not emit raw values, environment dumps, shell traces, or child command output that can reveal credentials.
   - Add small smoke tooling/tests using TDD if needed.

3. **Guarded non-secret apply** — builder, parent: smoke
   - Backup any profile/config file before mutation.
   - Upsert only non-secret routing/config keys.
   - Do not delete legacy secret-bearing entries in the same task.
   - Emit rollback instructions and verify the dry-run/report after apply.

4. **Runbook update** — docs/knowledge profile, parent: apply
   - Document what live proof succeeded, what config is required, rollback, and remaining limits.
   - Include explicit warnings about commands that can echo secrets.

5. **Independent QA** — qa profile, parent: docs
   - Re-run validation and live-safe smoke evidence.
   - Secret-scan source/docs/generated reports/logs.
   - Confirm backups exist and old secrets were not deleted unless separately approved.

6. **Synthesis / next-phase decision** — reviewer/synthesis profile, parent: QA
   - Classify next work as CERTAIN / LIKELY / SPECULATIVE / DISCARD.
   - Decide whether to expand rollout, remove old secrets under a separate approval, integrate consumers, add rotation/audit, or build UI.

## Safety rules

- Separate **credential presence** from **credential value**. Only the former belongs in logs/Kanban.
- Separate **non-secret apply** from **secret deletion**. Deleting old `.env` or config secrets should be a later human-approved card after live smoke, backup, and rollback are proven.
- Do not run `env`, `printenv`, `set -x`, or equivalent under credential-injection wrappers.
- If a temporary worker bridge is used to access credentials, record it as an operational bridge, not the long-term product invariant.
- Treat UI/menu-bar/app integrations as consumers until the credential authority is proven live in the core.

## Handoff wording

Use phrases like:

- "presence-only verification; no secret values observed"
- "blocked on non-secret org id/config, not on token value"
- "apply is limited to non-secret routing settings"
- "old secret-bearing entries preserved pending separate deletion approval"
- "child process stdout/stderr is not scrubbed; do not run commands that print env"
