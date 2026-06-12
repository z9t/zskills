# auth-dish / Bitwarden Integration Pattern

## Architecture

Bitwarden Organization → Machine account (1 only) → Access token in macOS Keychain → auth-dish CLI → Queries Bitwarden Secrets API → Returns keys per profile

## One machine account, unlimited consumers

- **1 machine account** = 1 access token in Keychain
- **Every profile** references it — no per-profile Bitwarden logins
- Stays under 20-user limit easily

## Keychain storage

security add-generic-password -a "BW_ACCESS_TOKEN" -s "auth-dish" -w "<token>"

Python keyring reads it: keyring.get_password("auth-dish", "BW_ACCESS_TOKEN")

Troubleshooting: If keyring.get_password returns None, login keychain may not be in search list:
security list-keychains -d user -s login.keychain

## Bitwarden endpoints
- Identity: https://vault.bitwarden.com/identity
- API: https://vault.bitwarden.com/api

## SDK: bitwarden_sdk v2.1.0
- pip install bitwarden_sdk-2.1.0-cp39-abi3-macosx_11_0_arm64.whl
- Hermes venv: /Users/max/.hermes/hermes-agent/venv/bin/pip3.11 install <whl>

## Credential flow
1. auth-dish gets request: get_key("seek", "OPENROUTER_API_KEY")
2. Reads access token from Keychain
3. Authenticates to Bitwarden via machine account
4. Queries vault item matching profile name
5. Returns decrypted key value
6. CLI wrapper (bw-env) injects as env var before launching command

## Integration points
- auth-dish CLI (Python, poolette-based): core key resolution
- bw-env wrapper: prepend to any Hermes command to inject env from Bitwarden
- menu bar app (Swift, future): status, setup, profile switching

## Files
- Project: ~/Documents/Code/auth-dish/
- Design doc: BITWARDEN-DESIGN.md
- Stage 0 plan: STAGE0.md
- NotebookLM: alias auth-dish (25 sources)
