# Python Keyring Fallback (macOS)

When `keyring.get_password()` fails on macOS (error -60006 / `errSecAuthFailed`), the Python process doesn't have macOS keychain access.

## Root Cause

- The macOS `keyring` backend uses the Security framework via CFFI.
- Hermes venv Python lacks keychain entitlements.
- `security add-generic-password` prompts for GUI approval (which may be cancelled).
- The `keyring` macOS backend ignores explicitly-set keychain paths (issue #623).

## Fix: Plaintext Keyring Backend

```bash
pip install keyrings.alt
```

Then set the environment variable so keyring uses the file-based backend:

```bash
export PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring
```

Or add to `.env`:

```env
PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring
```

This stores passwords in `~/.local/share/python_keyring/keyring_pass.cfg` (mode 0600).

## Verification

```bash
python3 -c "import keyring; print('found:', bool(keyring.get_password('auth-dish', 'BW_ACCESS_TOKEN')))"
```

## Limitations

- File-based storage is plaintext (encrypted at rest by macOS but not by keyring itself).
- Acceptable for machine access tokens; avoid for user passwords or high-value secrets.
- Keychain is still the preferred primary store. This is a fallback for environments where keychain access is broken.
