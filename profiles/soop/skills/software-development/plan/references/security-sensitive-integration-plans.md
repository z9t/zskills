# Security-Sensitive Integration Plans

Use this reference when writing implementation plans for credential systems, local auth daemons/APIs, provider routing, quota ledgers, secret migration, or similar security-sensitive integrations.

## Durable lessons

- Keep the plan itself no-secret. Do not include live-looking tokens, provider keys, bearer tokens, org IDs, project IDs, recovery phrases, or raw environment dumps even as examples.
- Prefer synthetic placeholders that cannot be confused with real credentials, e.g. `synthetic-provider-secret`, `synthetic-client-token`, `OPENROUTER_API_KEY_PRIMARY` as a secret reference, not `sk-live-looking-value`.
- Distinguish credential references from credential values in every model and API contract. A reference such as `profile/OPENROUTER_API_KEY_PRIMARY` is allowed only when it is intentional metadata; a value is not.
- For integrations that absorb functionality from another project, inspect the target repo and the reference repo read-only, then write the plan into the target repo only.
- Treat archived or reference projects as source material, not dependencies, unless the user explicitly asks for a runtime dependency.
- In plans for local API/proxy work, explicitly define the trust boundary: client-facing token, backend provider credential, local-only bind policy, scope checks, quota ledger, and no raw-key response policy.
- Include a validation step that searches generated plan/docs/tests for live-looking token patterns and placeholder corruption before finalising.

## Suggested plan sections

Add these sections when relevant:

1. **Credential boundary:** who authenticates to whom; where raw values live; which component may hold values in memory.
2. **No-secret output contract:** CLI, HTTP, logs, tests, docs, support summaries, and status payloads.
3. **Live-operation gate:** what is explicitly not authorised without human approval.
4. **Reference-source handling:** which repos/files were read, and whether they are copied, ported, or only conceptual references.
5. **Validation:** targeted tests, full project gates, and pattern checks for live-looking tokens.

## Common pitfalls

- Writing a sample `api_key = "sk-..."` into the plan or fixture. Use a synthetic non-provider-looking value instead.
- Marking a pool config field like `secret_key` as forbidden just because it contains `key`; in AuthDish-style systems, `secret_key` is the environment-variable reference name, not the secret value.
- Returning raw backend API keys over HTTP in an MVP selection API. Start with metadata-only selection or proxy mode unless the user explicitly approves lease/reveal semantics.
- Letting a quota ledger store prompts, completions, raw headers, or request bodies. Store counters, statuses, ids, and timestamps only.
