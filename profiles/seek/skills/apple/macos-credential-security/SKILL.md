---
name: macos-credential-security
description: Manage API keys, tokens, and credentials on macOS — Keychain storage, Bitwarden SDK integration, keyring backend selection, security best practices. Use when setting up credential storage, debugging Keychain access, configuring machine accounts, or building credential management into a project.
---

# macOS Credential Security

## When to Use

- Setting up credential storage for a new service or profile
- Debugging macOS Keychain access failures (keyring not found, permission denied)
- Configuring a Bitwarden machine account for credential dispensation
- Building credential management into a project (auth-dish architecture)
- Migrating from .env files to Keychain-backed storage
- Any error involving `keyring.backends.macOS.api.Error` or `errSecAuthFailed`

## Architecture Overview

The credential stack has three tiers, from most secure to fallback:

```
1. macOS Keychain (primary) — native Security framework
2. keyrings.alt plaintext backend (fallback) — encrypted store at ~/.local/share/python_keyring/
3. .env files (legacy/deprecated) — avoid for production credentials
```

For production use, aim for tier 1 with tier 2 as fallback. Never commit tier 3 to version control.

## macOS Keychain Access

### Storing a token

```bash
security add-generic-password \
    -a "ACCOUNT_NAME" \
    -s "SERVICE_NAME" \
    -w "your-token-here" \
    -A
```

Flags:
- `-a` — account name (e.g. `BW_ACCESS_TOKEN`)
- `-s` — service name (e.g. `auth-dish`)
- `-w` — the token value (put in quotes)
- `-A` — allow any app to access without prompting (needed for headless workers)
- `-U` — update if exists

### Storing to a specific keychain

By default, writes go to the login keychain. If the default keychain isn't set correctly:

```bash
security add-generic-password \
    -a "ACCOUNT_NAME" \
    -s "SERVICE_NAME" \
    -w "token-value" \
    -A -U \
    /Users/max/Library/Keychains/login.keychain-db
```

### Retrieving a token

```bash
security find-generic-password -a "ACCOUNT_NAME" -s "SERVICE_NAME" -w
```

If it fails despite being stored, the default keychain may be wrong. Check:

```bash
security default-keychain
security list-keychains
```

Fix by setting login keychain as default:

```bash
security default-keychain -s /Users/max/Library/Keychains/login.keychain-db
security list-keychains -d user -s login.keychain
```

### Granting keychain access to a specific binary

```bash
security add-generic-password \
    -a "ACCOUNT_NAME" \
    -s "SERVICE_NAME" \
    -w "token-value" \
    -T /path/to/binary
```

Add multiple `-T` flags for additional binaries. `-A` is a shortcut for "allow all" (less secure).

## Python keyring Library

### The macOS backend issue

The `keyring` library (v5.x) uses the macOS Keychain backend by default on macOS. However, it has a known issue (#623) where specifying a keychain path is silently ignored. It searches the system's default keychain, which may not be the login keychain.

**Error -60006 (errSecAuthFailed):** Means the Python binary doesn't have keychain access permissions. Run `security add-generic-password ... -T /path/to/python` to grant it.

### Forcing the plaintext fallback

When the macOS Keychain is unreachable (sandbox environments, headless workers, permission issues):

```python
# .env or environment
PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring
```

This backend stores credentials in `~/.local/share/python_keyring/keyring_pass.cfg` (encrypted). Install with:

```bash
pip install keyrings.alt
```

### Setting a password via Python

```python
import keyring

# Store
keyring.set_password("service-name", "account-name", "token-value")

# Retrieve
token = keyring.get_password("service-name", "account-name")
```

### Verifying across backends

```python
import os

# Force plaintext
os.environ["PYTHON_KEYRING_BACKEND"] = "keyrings.alt.file.PlaintextKeyring"
import keyring
keyring.core.init_backend()
print(keyring.get_password("auth-dish", "BW_ACCESS_TOKEN"))  # Should work
```

## Bitwarden Machine Account

### Setup

1. Create a Bitwarden Organization (free trial supports limited machine accounts)
2. Create a **machine account** (not user account) in Settings → Organization → Machine Accounts
3. Generate an access token
4. Store the token in macOS Keychain (see above)

### Configuration

```python
# Required identifiers
ORG_ID = "37fd80ed-5fb6-4a39-a235-b4540130820b"
PROJECT_ID = "36eca7f4-8f95-475a-a816-b4540146c5ad"

# API endpoints
BW_IDENTITY_URL = "https://vault.bitwarden.com/identity"
BW_API_URL = "https://vault.bitwarden.com/api"
```

### Machine account limits

- One machine account can serve unlimited consumers
- Keep under 20 machine users for the free trial
- One machine account per project is the right ratio

## Vault Item Structure

Organize by profile/service:

| Vault Item | Contains |
|---|---|
| `seek` | OPENROUTER_API_KEY, GITHUB_TOKEN, OPENROUTER_EMBED_ONLY |
| `soop` | TELEGRAM_BOT_TOKEN, OPENROUTER_API_KEY |
| `provider-keys` | MINIMAX_KEY, DEEPSEEK_KEY, GROK_KEY |
| `infrastructure` | CLOUDFLARE_TOKEN, NS1_KEY |

Each item = one secure note with custom fields. Field names should match env var names.

## macOS 26 (Sequoia) Keychain & CLI Regressions

As of macOS 26.5, several `security` CLI subcommands are partially or fully broken:

- **`security list-keychains -s`** returns exit 0 but does NOT change the keychain search list. The real search list lives in `com.apple.security.plist` → `DLDBSearchList`. Read with `defaults read com.apple.security`.
- **`security default-keychain -s`** returns exit 0 but `security default-keychain` still reports "A default keychain could not be found."
- **`security create-key`** no longer exists. The `-s` flag for signing keys is unrecognised.
- **`security create-keypair`** exists but there is no corresponding `security create-certificate` — you can generate a keypair but not wrap it in a self-signed certificate from the CLI.
- **`security import` of PKCS12** — the `-x` flag is CRITICAL. Without it, the certificate imports but the private key doesn't associate, and codesign reports "no identity found." With `-x`, `security find-identity` reports valid identities, but codesign may still fail if the keychain isn't in DLDBSearchList.
- **`certtool c`** (at `/usr/bin/certtool`) can create keypair + self-signed cert from CLI, but it's interactive and the key is stored as a generic item (class 0x00000010) rather than a CSSM private key — `security find-identity` can't pair it. Full input sequence: `printf "Label\nr\n2048\ny\ns\n2\ny\nCN\n\n\n\n\n\ny\ny\n" | certtool c k=<keychain> x=a`
- **Agent-created keychains** store their passwords in `.pass` files alongside the `.keychain-db` file (e.g. `SOOPBar.keychain.pass`). The contents are base64-encoded random strings, directly usable with `security unlock-keychain -p "$(cat <file>)"`. Keychain files are found at `~/Library/Application Support/<app-name>/signing/<Name>.keychain-db`. The keychain search list in `com.apple.security.plist` DLDBSearchList must reference the exact `.keychain-db` file (not `.keychain` — a symlink doesn't help on macOS 26).

**The reliable path on macOS 26 for code-signing certs:** `security import -x` with a PKCS12, plus ensuring the target keychain is in `com.apple.security.plist` DLDBSearchList. **Do not use `certtool c` — it stores the key as a generic item that codesign can't pair.** See `references/certtool-prompt-sequence.md` for the full interactive prompt map if you ever need it for non-code-signing use.

## Codesign Popup Storm (agent-triggered)

**See `references/macos26-codesign-popup-storm.md` for full session notes, process chain, and all commands tried.**

**Symptoms:** Repeated keychain unlock prompts from codesign, triggered by `hermes update` or `hermes desktop --build-only`. The popup re-appears 4+ times because electron-builder retries codesign in a loop.

**Root cause chain:**
```
hermes -p <profile> update → hermes desktop --build-only → electron-builder → codesign --sign "<identity>"
```
An agent (e.g. designer/soop profile) may have created a self-signed cert in a custom keychain with a password the user doesn't know. electron-builder auto-discovers this identity and tries to use it, triggering the keychain unlock prompt.

**Immediate fix — disable codesign in desktop builds:**
Patch `~/.hermes/hermes-agent/apps/desktop/package.json`:
```json
"builder": "cross-env CSC_IDENTITY_AUTO_DISCOVERY=false NODE_OPTIONS=--max-old-space-size=16384 electron-builder",
```
The `CSC_IDENTITY_AUTO_DISCOVERY=false` env var tells electron-builder to skip signing entirely. Hermes's own `hermes_cli/main.py` does an ad-hoc `codesign --sign -` afterward, which requires no identity.

**To kill a stuck build chain:**
```bash
pkill -f "hermes.*desktop.*build" 2>/dev/null
pkill -f "electron-builder" 2>/dev/null
pkill -f "codesign.*Local Code Signing" 2>/dev/null
```
Check the parent chain first — `ps aux | grep hermes.*desktop` to find the top-level process. Kill from the top down to prevent re-spawning.

**Custom keychain cleanup:** If Keychain Access shows keychains named "BriefWeaverBar" or "SOOPBar" (agent-created, password unknown), delete them: File → Delete Keychain "<name>". They are useless without the password.

## Pitfalls

1. **Keychain not found despite storing.** The `keyring` macOS backend searches the default keychain, which may not be the login keychain. Fix: set `default-keychain` to login keychain, or use the `PYTHON_KEYRING_BACKEND` plaintext fallback. **On macOS 26, `security default-keychain -s` may silently fail** — check with `security default-keychain` after setting.

2. **Backend ignores keychain path.** Known issue #623 in keyring v5.x. Explicit keychain paths are silently ignored. Don't try to specify a path — use one of the workarounds above.

3. **security command prompts for GUI auth.** The `-A` flag (allow any app) should suppress this, but some macOS versions prompt anyway. Use `-T /path/to/python` to pre-authorize specific binaries. The prompt may appear behind other windows. **macOS 26 note:** `security create-keychain` triggers a GUI password prompt even when `-p` is supplied — the prompt is for admin authorisation, not the keychain password.

4. **Default keychain not set.** After system changes, the default keychain can become unset entirely. Check with `security default-keychain` and fix with `security default-keychain -s <path>`. On macOS 26, this command may silently fail — verify by running `security default-keychain` immediately after.

5. **Storing in .env as fallback.** If Keychain is unreachable, the root `.env` file can hold an emergency fallback. Never commit to version control. Mark clearly: `# Keychain fallback — remove after fixing access`.

6. **Self-signed cert via CLI is broken on macOS 26.** The openssl → PKCS12 → `security import` pipeline imports the cert but codesign can't find the private key even though `security find-identity` lists it as valid. Use Keychain Access GUI instead (see "Codesign Popup Storm" section above for the prevention approach).

8. **CLI-first preference.** User pushed back when GUI was suggested as the "easiest path." Always exhaust CLI approaches fully before mentioning Keychain Access GUI. Even when the CLI is partially broken (macOS 26), try `certtool c`, `security import -x`, `security create-keypair`, and `com.apple.security.plist` manipulation before suggesting the Certificate Assistant. Only offer GUI as last resort, and frame it as "here's the CLI limitation" not "GUI is easier."
