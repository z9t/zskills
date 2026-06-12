# Python Keyring Fallback for macOS

## Problem
The `keyring` library's macOS backend uses the Security framework via ctypes.
When called from a Hermes sandbox or non-GUI process, it fails with:

- `errSecAuthFailed` (-60006) — "Can't store password on keychain"
- "The specified keychain could not be found" — sandbox `~` vs real `~`
- "authorization was canceled by the user" — prompt behind active window

## Root cause
The Hermes sandbox has a different `$HOME` than the real user home.
`keyring.backends.macOS.Keyring` uses the default keychain (System.keychain),
but the token was stored in the login keychain. The library ignores the
`keychain` parameter (known issue #623).

## Fix: Plaintext Keyring Fallback

### 1. Install the fallback backend
```bash
pip install keyrings.alt
```

### 2. Set the env var
```bash
export PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring
```

Add to `~/.hermes/.env`:
```
PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring
```

### 3. Store the password
```python
import keyring, os
os.environ["PYTHON_KEYRING_BACKEND"] = "keyrings.alt.file.PlaintextKeyring"
keyring.set_password("auth-dish", "BW_ACCESS_TOKEN", "the-token")
```

### 4. Verify
```python
print(bool(keyring.get_password("auth-dish", "BW_ACCESS_TOKEN")))
# → True
```

## What doesn't work
- `keyring.set_password()` from Hermes sandbox — errSecAuthFailed
- `security -A` — still prompts for authorization
- Setting `Keyring.keychain` — ignored by the library (issue #623)
