# Local macOS credential product pivot

Use when a Kanban board or staged implementation plan for a credential/auth utility is corrected from remote/Linux/server execution to a local macOS product.

## Trigger signals

- User says the product will eventually be a Mac thing, menu bar app, Soop Bar/Super Bar feature, or Keychain-backed utility.
- A plan assumes Zed/Linux hosting but the product depends on macOS Keychain, menu bar UX, local profiles, Launch Services, signing, notarization, or user-local config mutation.
- A credential helper is meant to be available both standalone and bundled inside a larger local app.

## Required response

1. Stop treating the remote/Linux machine as the execution home.
2. Record an explicit decision artifact in the project, for example `DECISIONS.md`:
   - local macOS-first;
   - standalone product plus bundled/integrated capability;
   - macOS Keychain as the only root-token store;
   - no live secrets in logs, Kanban, `.env`, docs, screenshots, tests, or generated reports.
3. Update stage docs and active card comments before dispatching more work.
4. Reframe the board from hosted-service work to local product work.
5. Keep real credential provisioning and profile mutation as blocked human gates.

## Product boundary pattern

For a credential product such as auth-dish:

- The standalone product owns credential storage, retrieval, redaction, profile-to-secret resolution, child-process environment injection, and audit events.
- The bundled app integration, e.g. Soop Bar/Super Bar, consumes the standalone product/core and may surface status/setup flows.
- The bundled app must not duplicate secret-handling logic.
- Workers/profiles receive credentials through wrapper/API contracts, not raw `.env` secrets.

## Recommended execution order

1. Architecture/product-boundary decision and acceptance gates.
2. CLI/core proof with synthetic fixtures and fake providers.
3. Redaction and no-secret-leak tests before live credentials.
4. Platform credential store adapter, e.g. macOS Keychain, protocol-backed and testable without touching real secrets.
5. External credential authority adapter with fakes first.
6. Child-process env wrapper that injects only into the child process and preserves exit/stdin/stdout semantics.
7. Human-gated live credential smoke.
8. First low-risk profile migration via backup + dry-run + explicit approval for destructive changes.
9. Minimal menu bar/status shell over the proven core.
10. Bundled app integration as a consumer of the core.

## Source-priority correction pattern

If research supersedes an older design doc, make the priority explicit in project docs and Kanban comments. For example:

1. `DECISIONS.md` — product/platform/security boundaries.
2. Research handoff — SDK/API implementation reality.
3. Stage plan — staged project direction.
4. Kanban decomposition — current task graph.
5. Older design docs — historical unless explicitly reaffirmed.

Do not let workers continue following old diagrams or sketches when current SDK/API research contradicts them.

## Pitfalls

- Do not send macOS-specific implementation to Linux just because that machine has more worker profiles.
- Do not make the menu bar app own credentials before the CLI/core contract and redaction tests are proven.
- Do not unblock real credentials to speed up scaffold work; fakes should carry early implementation.
- Do not allow old secure-note/custom-field or vault-shape assumptions to survive when SDK research shows a different API surface.
- Do not store environment-specific worker crashes as product rules; fix routing/assignee/profile setup separately and keep the product plan clean.
