# macOS Keychain Human Gates for Credential-Gated Boards

Use this when a Kanban workstream depends on a real macOS Keychain credential, but implementation can proceed with synthetic/fake clients until the human gate is satisfied.

## Pattern

1. Keep the real credential card blocked until the credential is verified by presence only.
2. Store the expected Keychain coordinates in the card body and comments:
   - service, e.g. `auth-dish`
   - account, e.g. `BW_ACCESS_TOKEN`
3. Never ask the user to paste the token into chat, Kanban, docs, logs, or `.env`.
4. Verify presence only; never print or retrieve the value in command output.
5. If verification fails after the user says they saved it, assume service/account/backend mismatch before unblocking.
6. Comment the card with the exact safe checks performed and leave it blocked until either:
   - presence is verified under the expected coordinates, or
   - the user explicitly changes the expected coordinates/design.

## Presence-only checks

macOS Security CLI:

```bash
security find-generic-password -s <service> -a <account> >/dev/null 2>&1
```

Python keyring:

```python
import keyring
present = bool(keyring.get_password("<service>", "<account>"))
print("present:", present)
```

If backend ambiguity is possible, force the macOS backend:

```python
import keyring
from keyring.backends.macOS import Keyring

keyring.set_keyring(Keyring())
present = bool(keyring.get_password("<service>", "<account>"))
print("present:", present)
```

## Safe save prompt

Give the user an interactive prompt that hides input and writes directly to Keychain:

```bash
python3 - <<'PY'
import getpass
import keyring
from keyring.backends.macOS import Keyring

keyring.set_keyring(Keyring())

token = getpass.getpass("Paste token: ")
keyring.set_password("<service>", "<account>", token)
print("saved:", bool(keyring.get_password("<service>", "<account>")))
PY
```

Replace `<service>` and `<account>` before handing this to the user.

## Pitfalls

- `security` and Python `keyring` may not see the same item if the user saved it under a different account/service or if a different backend/user context was used.
- Do not unblock just because the user says "saved" if the implementation depends on exact service/account lookup and your presence-only check cannot find it.
- Do not turn transient backend availability into a durable claim that Keychain/keyring is broken; record the expected save/check recipe instead.
- For local macOS-first products, treat the credential gate as a product acceptance gate, not just a deployment setup task.
