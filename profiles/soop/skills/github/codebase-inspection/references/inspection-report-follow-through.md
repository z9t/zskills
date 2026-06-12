# Inspection Report Follow-through Pattern

Use this reference when a user brings a subagent/external engineering report and asks how things are going, what matters, or what should happen next.

## Pattern

1. Treat the report as evidence, not as a final answer.
2. Separate findings into:
   - immediate safety/security blockers,
   - architecture/product-boundary decisions,
   - implementation tasks,
   - quality gates/tooling gaps.
3. If the user values durable architecture artifacts or has not authorized implementation, create the smallest project artifact first: ADR, plan, eval note, or checklist.
4. Keep the action scoped:
   - no live credentials,
   - no `.env` reads,
   - no Keychain/Bitwarden/provider calls,
   - no DNS or infrastructure mutations,
   - no broad refactors bundled with docs.
5. Validate locally with readback and cheap hygiene checks (`git diff --check` is usually enough for docs).
6. Commit only the artifact if committing is appropriate.
7. Name the next concrete implementation slice, but do not start it unless requested.

## DNSDish/auth-dish example

An inspection identified duplicate credential stores and hardcoded credential paths across DNSDish and auth-dish. The valuable first step was not a refactor. It was an ADR in DNSDish defining a narrow `DNSCredentialResolving` boundary, making auth-dish the credential resolver, preserving macOS Keychain as the root token store, and deferring daemon/API integration until auth-dish daemon mode is stable.

The successful scope was:

- create `docs/adr/ADR-auth-dish-credential-adapter.md`,
- define Swift protocol/data model shapes and migration implications,
- state secret-handling rules,
- describe synthetic-only tests,
- commit only that ADR.

The avoided scope was equally important:

- do not read `.env`, Keychain, Bitwarden, or provider credentials,
- do not call live auth-dish or DNS providers,
- do not mutate DNS,
- do not begin broad implementation before the architecture boundary is recorded.
