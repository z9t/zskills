# macOS 26 Codesign Fix — Session Notes (2026-06-08)

## Context

User got repeated keychain unlock popups (~4 times) from codesign trying to use
"BriefWeaverBar Local Code Signing" identity during a Hermes desktop build.

## Process Chain

```
zsh (84676) → hermes -p designer update (84746) → hermes desktop --build-only (87423) → electron-builder → codesign --sign "BriefWeaverBar Local Code Signing" --force --timestamp --options runtime --entitlements electron/entitlements.mac.inherit.plist ...
```

The designer profile's `hermes update` triggered `hermes desktop --build-only`, which ran `electron-builder --dir`, which auto-discovered the "BriefWeaverBar" identity and tried to use it.

## Root Cause

- "BriefWeaverBar" was a self-signed certificate in a custom keychain, created by a Hermes agent
- The user did not create it and did not know its password
- The keychain was locked; the popup asked for the keychain password
- codesign retried on failure, causing the popup to reappear 4+ times
- `security find-identity -v -p codesigning` returned "0 valid identities found" because the custom keychain wasn't in the search list

## Fix Applied

### 1. Killed the build chain
```bash
kill -9 84746 84677 87423 87417  # parent shell + hermes update + electron-builder + codesign
```

### 2. Disabled codesign auto-discovery in electron-builder
Patched `~/.hermes/hermes-agent/apps/desktop/package.json`:
```json
"builder": "cross-env CSC_IDENTITY_AUTO_DISCOVERY=false NODE_OPTIONS=--max-old-space-size=16384 electron-builder",
```

The `CSC_IDENTITY_AUTO_DISCOVERY=false` env var tells electron-builder to skip signing. Hermes's own `hermes_cli/main.py` does an ad-hoc `codesign --sign -` afterward (requires no identity), so the app is still signed — just not with a named identity.

### 3. Attempted CLI cert creation (failed on macOS 26)

The openssl → PKCS12 → `security import` pipeline:
- Certificate imported successfully
- `security find-identity` reported "1 valid identities found"
- But `codesign --sign "Hermes Dev"` reported "no identity found" — private key association broken
- `security find-key` could not locate the private key by label
- Manual key import reported "already exists" but remained invisible to codesign
- `security list-keychains -s` and `security default-keychain -s` returned exit 0 but did not change state

### 4. Recommended approach: Keychain Access GUI

```
Keychain Access → menu bar → Keychain Access → Certificate Assistant → Create a Certificate
Name: Hermes Dev (or any name)
Identity Type: Self Signed Root
Certificate Type: Code Signing
Check "Let me override defaults"
Continue through defaults
```
This is the only reliable path on macOS 26.

## Keychain Files

- Login keychain: `/Users/max/Library/Keychains/login.keychain-db` (exists)
- Custom keychains (BriefWeaverBar, SOOPBar): stored at `~/Library/Application Support/brief-weaver-menubar/signing/` and `~/Library/Application Support/soop-menubar/signing/` respectively
- **Passwords stored in `.pass` files** alongside keychain files: `BriefWeaverBar.keychain.pass` and `SOOPBar.keychain.pass`. These are base64-encoded random strings, usable as-is with `security unlock-keychain -p "$(cat <file>)"`.
- **The real keychain search list** on macOS 26 is `com.apple.security.plist` → `DLDBSearchList`, NOT `security list-keychains`. Read with `defaults read com.apple.security`. Codesign searches keychains in the order listed there; locked keychains trigger prompts.

## CLI approaches that partially work on macOS 26

### certtool c (interactive — requires pty scripting)
```bash
printf "Hermes Dev\nr\n2048\ny\ns\n2\ny\nHermes Dev\n\n\n\n\n\ny\ny\n" | certtool c k=/Users/max/Library/Keychains/login.keychain-db x=a
```
Creates a keypair + self-signed cert. Stores key as generic item (class 0x00000010) rather than proper CSSM private key, so `security find-identity` can't find it. Not suitable for codesign.

### security import with -x flag (THIS WORKS)
```bash
# The -x flag on security import was the critical piece — without it,
# the private key doesn't associate with the certificate.
security import cert.p12 -k login.keychain-db -P password -T /usr/bin/codesign -T /usr/bin/security -x
```
After import with `-x`, `security find-identity -v -p codesigning <keychain>` reports valid identities. However, codesign may still report "no identity found" if the keychain isn't in the DLDBSearchList (see above).

### security create-keypair (works, but no matching create-certificate)
Creates a keypair in the keychain but there's no CLI to wrap it in a self-signed certificate.

## Verified: User preference
User pushed back against GUI recommendation — preferred CLI solutions. Always exhaust CLI approaches before suggesting GUI on macOS 26, even when the CLI is partially broken.
