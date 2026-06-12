# Credential-gated Stage 0 board pattern

Use this when a project depends on real credentials or external accounts, but most Stage 0 work can proceed safely with mocks/fakes.

## Core rule

Split real-secret provisioning into an explicit human-gate card and keep every implementer/reviewer card secret-free by default. Do not let builders access or print live tokens. Builders should deliver mocks, dry-runs, backup/diff plans, and guarded integration points until the human gate is complete.

## Recommended task graph

1. `architect` — architecture and acceptance gates
   - Convert source docs/specs into module boundaries, exact stage slices, canonical commands, security invariants, and stop conditions.
   - Explicitly name any superseded/legacy board cards or prior plans so workers do not follow stale scope.

2. `research` — SDK/provider/OS credential-store research
   - Verify concrete API/SDK/keychain constraints from local docs or authoritative web docs.
   - Include mocking strategy and risks such as rate limits, naming conventions, field mapping, and token storage.
   - No live login and no token access.

3. Human gate — credential/account provisioning
   - Assign to `soop`/operator and leave blocked until the human confirms setup.
   - Success criteria should confirm account/item/naming convention and credential-store location without ever pasting the secret value into Kanban/logs/files.

4. `builder` — scaffold and mocked client/library
   - Depends on architecture/research as needed.
   - Use synthetic fixtures and fake clients first.
   - Enforce that token sources come only from the approved credential-store abstraction; no `.env` fallback for master/access tokens unless the architecture explicitly permits it.

5. `builder` — wrapper/integration behavior
   - Build child-process wrappers or integration seams with fake clients.
   - Preserve stdin/stdout/stderr/exit-code behavior and redact secret-like values in logs/errors.

6. `builder` — guarded migration/dry-run
   - Depends on implementation plus human gate if live migration is required.
   - Identify paths without printing secrets, create backups, produce diffs, and stop at dry-run if the real account/token/item is not available.
   - Never delete existing `.env` secrets without explicit human approval.

7. `knowall` — operator runbook
   - Document setup, naming, rollback, test commands, known limits, and how future profiles/services migrate.
   - Explain secret handling without including secret values.

8. `qa-eval` — independent verification
   - Re-run exact tests/smokes in a clean shell.
   - Verify no token appears in files/logs produced by tests.
   - Do not modify code.

9. `knall` — phase synthesis
   - Classify remaining recommendations CERTAIN/LIKELY/SPECULATIVE/DISCARD.
   - Decide whether the next phase should prioritize live integration, more migrations, product integration, rotation policy, or more stabilization.

## Handoff details to include

- Board slug and default workdir.
- Source spec paths and any docs aliases/search commands.
- Core invariant in every card, e.g. "one machine account; token stored in OS credential store; never in `.env`; no token printed/copied/committed."
- Exact success criteria and deadlines.
- Parent dependencies at card creation time, not prose-only waits.
- If earlier cards exist from a wrong scope, archive/supersede them or explicitly mark them superseded before creating the new chain.

## Verification snapshot before reporting

After creating/updating the board, run a status split and report only actionable state:

- board stats
- running cards
- blocked human gates
- todo/queued chain
- done/archived/superseded notes when relevant

Avoid claiming workers are available by name unless you verified the local profile list or the board already has active assignees with those names.
