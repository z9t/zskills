# macOS Keyring / Keychain Troubleshooting

## Common Failure Pattern

Python `keyring.get_password("auth-dish", "BW_ACCESS_TOKEN")` returns None despite the credential being stored in the user's login keychain. This happens because keyring's macOS backend only searches the default keychain, and the default keychain may be the System keychain while the credential is in the login keychain.

## Diagnosis

```bash
# Check keychain search list
security list-keychains -d user

# If login.keychain is not in the list:
security find-generic-password -s "auth-dish" -a "BW_ACCESS_TOKEN" -w
# Returns: "The specified item could not be found in the keychain."

# But with explicit path:
security find-generic-password -s "auth-dish" -a "BW_ACCESS_TOKEN" -w /Users/max/Library/Keychains/login.keychain-db
# Returns: the token (in hex)
```

## Fix Options

### Option A: Add login keychain to default search (preferred)
```bash
security list-keychains -d user -s /Users/max/Library/Keychains/login.keychain-db
python3 -c "import keyring; print(bool(keyring.get_password('auth-dish', 'BW_ACCESS_TOKEN')))"
# Should return True
```

### Option B: Plaintext keyring fallback
Set in the affected profile's `.env`:
```
PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring
```
Store credential via plaintext backend (writes to `~/.local/share/python_keyring/`).

### Option C: Direct `security` CLI
```bash
security add-generic-password -a "BW_ACCESS_TOKEN" -s "auth-dish" -w "token-value" -A -U /Users/max/Library/Keychains/login.keychain-db
```

## Keyring macOS Known Issue
- The `Keyring.backends.macOS` backend ignores explicitly set keychain paths (known issue #623)
- It only searches the default keychain — ensure login.keychain is the default
- Error -60006 (`errSecAuthFailed`) when the process can't access keychain