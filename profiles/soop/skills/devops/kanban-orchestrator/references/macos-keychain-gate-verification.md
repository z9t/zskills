# macOS Keychain credential-gate verification

Use this reference when a Kanban workstream has a human-gated macOS credential step, especially for local macOS products that must keep live secrets out of logs, cards, `.env`, screenshots, test artifacts, and generated docs.

## Core rule

Do not read or print the secret value. Verify presence only, and record only non-secret coordinates such as service/account names and backend names.

For auth-dish-style gates, the canonical coordinates are:

- service: `auth-dish`
- account: `BW_ACCESS_TOKEN`

## Verification sequence

1. Ask the human to confirm they saved the credential under the exact expected service/account.
2. Run presence-only checks if available; redirect secret-bearing output away from the transcript.
3. If direct Keychain checks cannot see the item from a sandboxed/worker context, do not claim the product invariant is broken. Distinguish:
   - product invariant: final product should use macOS Keychain as the root token store;
   - worker bridge: a Hermes/Kanban worker may need an explicitly configured keyring backend or fallback to access a test/handoff credential.
4. If the human has verified the item through the full keychain path or a configured worker fallback, unblock/complete the human gate only if the next tasks do not require printing or migrating real secret values.
5. Record the caveat in Kanban metadata/comments: which backend/path is expected, whether the agent observed the value (`false`), and whether the bridge is temporary or product-approved.

## Safe Kanban completion shape

Use completion metadata like:

```json
{
  "human_confirmed": true,
  "service": "auth-dish",
  "account": "BW_ACCESS_TOKEN",
  "secret_value_observed_by_agent": false,
  "direct_keychain_visible_from_worker": false,
  "worker_backend": "keyrings.alt.file.PlaintextKeyring",
  "caveat": "Fallback backend is a worker access bridge, not the long-term product invariant."
}
```

## Pitfalls

- Do not paste the token into Kanban or tool output to prove it exists.
- Do not keep a human gate blocked forever only because the current sandbox cannot see the login keychain, if the human has independently verified the expected coordinates and downstream tasks remain fake/redaction-gated.
- Do not silently bless plaintext or file-backed keyrings as the final product design for a Keychain-first macOS app. If used, label them as temporary worker bridges.
- Do not convert a setup quirk into a permanent negative rule like “macOS Keychain does not work.” Capture the bridge/caveat instead.
