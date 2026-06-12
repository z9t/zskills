# Local-platform product pivot

Use this when an active/planned Kanban workstream is corrected from remote/server/Linux execution to a local platform product, especially macOS products involving Keychain, menu bar apps, launch agents, local profile mutation, or packaging/signing.

## Trigger

The user says or implies:

- The product is eventually Mac-facing or local-only.
- Linux/Zed hosting was the wrong assumption.
- The product should be standalone but also bundled/integrated into a larger app.
- Do not kick off new execution yet; preserve the decision and planning context.

## Correct response pattern

1. Acknowledge the pivot and restate the new architecture boundary.
2. Do not create new execution cards unless the user explicitly asks.
3. Record the decision in durable project artifacts, commonly:
   - `DECISIONS.md` for confirmed product/platform decisions.
   - the relevant stage plan, e.g. `STAGE0.md`.
   - the Kanban decomposition/rollup file, if one exists.
4. Add a concise comment to active Kanban cards so existing workers see the corrected direction.
5. If the old board contains wrong-hosting assumptions, mark those assumptions as superseded rather than silently leaving split-brain context.
6. Keep human/secrets/profile-mutation gates blocked.

## Product boundary template

```markdown
## Confirmed decisions

- <product> is local <platform>-first.
- <product> is both standalone and bundled/integrated into <larger product>.
- <platform credential store> is the only root token store.
- Live secrets must not appear in logs, Kanban, `.env`, test artifacts, docs, or reports.

## Boundary

- <product> owns credential storage/retrieval/redaction and child-process or app integration primitives.
- <larger product> may surface status/setup flows but must not duplicate secret-handling logic.
- Remote/Linux machines may be used for research/docs/platform-independent review only unless explicitly reassigned.
```

## Kanban comment shape

```text
DECISION UPDATE from <user/profile>: <product> is local <platform>-first, not <old-hosting-assumption>; it must be standalone and bundled/integrated inside <larger product>; <credential-store> is the only root token store; no live secret values in logs, Kanban, .env, test artifacts, docs, or reports. Treat <larger product> as a consumer/integration surface, not owner of credential internals. See <absolute path to DECISIONS.md>.
```

## Stop conditions

- Do not proceed with implementation when the user is only confirming decisions.
- Do not hand Mac-specific work to Linux/Zed just because profiles exist there.
- Do not infer credential provisioning is done; leave it as a blocked human gate until explicitly confirmed.
- Do not store secret values in memory, Kanban, docs, or examples.
