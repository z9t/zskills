# Credential Routing Plan Pattern

Use this reference when planning AuthDish-style or similar credential-routing work where a local product accepts one app-facing token and rotates multiple backend provider credentials.

## Pattern

- Keep the product's credential authority boundary explicit before implementation.
- Distinguish app-facing client tokens from backend provider API credentials.
- Store backend provider credentials in approved secret backends; pool/config files contain references and metadata only.
- Treat the currently implemented backend as concrete and any newly added backend as a planned/gated adapter path unless live operations are explicitly approved.
- Add a narrow backend abstraction before adding another password-manager/secret-manager integration.
- Preserve no-secret guarantees in docs, tests, CLI output, API responses, logs, status payloads, and final responses.

## AuthDish/Poolette example

For AuthDish integrating Poolette-style smart API rotation:

- Bitwarden Secrets Manager is the currently implemented backend.
- Proton Pass may help manage the auth side, but should enter through a tested no-secret backend adapter, not ad hoc shell/API calls.
- macOS Keychain remains the local root token/session store unless explicitly redesigned.
- Pool definitions should include credential ids, provider ids, capabilities, use cases, weights, quotas, and secret references such as `poolette/OPENROUTER_API_KEY_PRIMARY`.
- The first API surface should be metadata-only selection and local proxy mode; do not return raw backend keys over HTTP in the MVP.

## Plan sections to update when this scope appears

- Current context / assumptions.
- Product terminology.
- Proposed approach.
- New/changed file overview.
- Credential-authority task(s).
- API/proxy tasks.
- No-secret regression tests.
- Risks and open questions.

## Safety language to include

- Live Bitwarden, Proton Pass, Keychain, or provider operations require explicit human approval.
- Tests use injected fakes and synthetic non-live-looking values.
- No raw provider keys, client tokens, request authorization headers, or backend session tokens are persisted or printed.
