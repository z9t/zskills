---
name: macos-code-signing
description: >
  Create self-signed code-signing certificates on macOS 26+ (Sequoia),
  manage custom keychains, suppress codesigning in electron-builder
  builds, and debug keychain search-list issues. Use when codesign
  prompts appear, when a build needs signing identities, or when
  setting up a new macOS dev machine for local app building.
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [macos, codesign, keychain, certificates, electron-builder]
    category: apple
---

# macOS Code Signing (macOS 26+)

Self-signed code-signing certificates for local development. No Apple
Developer account required.

## Quick reference

```bash
# Ad-hoc signing (always works, no cert needed)
codesign --sign - --force /path/to/app

# Verify
codesign -d -vv /path/to/app

# List valid code-signing identities
security find-identity -v -p codesigning /path/to/keychain-db
```

## macOS 26 caveats

The `security` CLI is partially broken on macOS 26 (Sequoia):
- `security list-keychains -d user -s` returns exit 0 but doesn't change the list
- `security list-keychains` only shows system keychain
- `security find-identity -v` (without keychain path) returns 0 identities
- Always pass the explicit keychain path to `security find-identity`

Keychain search list is stored in `com.apple.security.plist`:
```bash
defaults read com.apple.security
# DLDBSearchList array — keychains are enumerated here
```

## Creating a self-signed certificate (CLI)

The `certtool` utility (shipped with macOS) creates keypair + self-signed
cert in one step, but it's interactive. Drive it with `printf`:

```bash
printf "My Cert Name\nr\n2048\ny\ns\n2\ny\nMy Cert Name\n\n\n\n\n\ny\ny\n" | \
  certtool c k=/Users/max/Library/Keychains/login.keychain-db x=a
```

Prompt sequence: label, algorithm (r), key size (2048), confirm (y),
usage (s=signing), sig algorithm (2=SHA256), confirm (y), CN, 5 blank
RDN fields, confirm (y), final confirm (y).

**Pitfall**: On macOS 26, `certtool` stores keys as generic items
(class 0x00000010), not proper CSSM private keys. `security find-identity`
and `codesign` may not find them. Additionally, `certtool c` fails with
"Error retrieving default keychain" if no default keychain is set — this
is common on macOS 26 where `security default-keychain -s` silently fails.
Use the openssl + PKCS12 approach instead.

## Creating a self-signed certificate (openssl + import)

The more reliable approach on macOS 26:

```bash
# 1. Config
cat > /tmp/codesign.conf << 'EOF'
[ req ]
distinguished_name = req_distinguished_name
prompt = no
x509_extensions = v3_req
[ req_distinguished_name ]
CN = My Cert
[ v3_req ]
basicConstraints = critical, CA:FALSE
keyUsage = critical, digitalSignature
extendedKeyUsage = codeSigning
EOF

# 2. Generate key + cert
openssl req -new -x509 -days 3650 -config /tmp/codesign.conf \
  -newkey rsa:2048 -nodes \
  -keyout /tmp/my-cert.key -out /tmp/my-cert.crt

# 3. Bundle as PKCS12
openssl pkcs12 -export -in /tmp/my-cert.crt -inkey /tmp/my-cert.key \
  -out /tmp/my-cert.p12 -passout pass:somepass

# 4. Import — the -x flag is ESSENTIAL on macOS 26
security import /tmp/my-cert.p12 \
  -k /Users/max/Library/Keychains/login.keychain-db \
  -P somepass \
  -T /usr/bin/codesign \
  -T /usr/bin/security \
  -x

# 5. Verify (with explicit keychain path)
security find-identity -v -p codesigning \
  /Users/max/Library/Keychains/login.keychain-db
```

The `-x` flag on `security import` is critical — without it, the private
key isn't properly linked and codesign will report "no identity found."

## Electron-builder + Hermes desktop builds

### The full build chain

A `hermes desktop` (or `hermes desktop --build-only`) goes through:

1. `npm ci` at the repo root → installs 1337+ workspace dependencies
2. `npm run pack` in `apps/desktop/` →
   a. `npm run build` (tsc + vite)
   b. `npm run builder -- --dir` → electron-builder packages the .app
3. Hermes CLI post-build: `_desktop_macos_relaunch_fixup()` runs
   `codesign --force --deep --sign -` (ad-hoc) on the .app

Step 3 exists because ad-hoc signed apps break on relaunch after self-update
(the cdhash changes and Gatekeeper treats it as tampering). The fixup clears
quarantine xattrs and re-applies a clean ad-hoc signature.

**Critical guard**: step 3 is skipped when `CSC_LINK` or
`APPLE_SIGNING_IDENTITY` is set in the environment — so a properly signed
build is never clobbered.

### Suppressing codesigning (ad-hoc only)

When electron-builder triggers unwanted codesign attempts, add
`CSC_IDENTITY_AUTO_DISCOVERY=false` to the profile's `.env`:

```bash
echo 'CSC_IDENTITY_AUTO_DISCOVERY=false' >> ~/.hermes/profiles/<name>/.env
```

The Hermes CLI post-build step still ad-hoc signs, so the app works locally.

### Using a real self-signed certificate

On macOS 26, electron-builder (running via npm → cross-env → electron-builder
subprocess chain) **cannot discover keychain certificates** — it falls back to
ad-hoc signing even when valid certs exist. Setting `CSC_NAME="My Cert"`
is not enough.

To make electron-builder sign with a real cert:

1. Export the certificate + private key as a PKCS12 file (see openssl section above)
2. Set env vars before building:
   ```bash
   CSC_LINK=/path/to/my-cert.p12 \
   CSC_KEY_PASSWORD=somepass \
   hermes desktop --build-only --force-build
   ```
3. `CSC_LINK` presence also prevents the CLI post-build ad-hoc override

Verify after build:
```bash
codesign -d -vv release/mac-arm64/Hermes.app
# Should show: Signature=adhoc → Signature=<your cert CN>
```

## Custom keychains from agent-created menu bar apps

Agents that build macOS menu-bar apps (e.g. `designer`, `soop` profiles) may
create dedicated signing keychains. Two known examples:

```
~/Library/Application Support/brief-weaver-menubar/signing/BriefWeaverBar.keychain-db
~/Library/Application Support/brief-weaver-menubar/signing/BriefWeaverBar.keychain.pass
~/Library/Application Support/brief-weaver-menubar/signing/BriefWeaverBar.p12.pass

~/Library/Application Support/soop-menubar/signing/SOOPBar.keychain-db
~/Library/Application Support/soop-menubar/signing/SOOPBar.keychain.pass
~/Library/Application Support/soop-menubar/signing/SOOPBar.p12.pass
```

These directories contain three files per keychain:
- `.keychain-db` — the keychain file
- `.keychain.pass` — the keychain unlock password (plain text, base64-looking random string)
- `.p12.pass` — the PKCS12 import password (if the cert was imported from p12)

To unlock a keychain whose password you don't know:

```bash
PASS=$(cat ~/Library/Application\ Support/<app-name>/signing/<Name>Bar.keychain.pass)
security unlock-keychain -p "$PASS" <path-to-keychain-db>
```

These keychains are registered in the search list at
`com.apple.security.plist` → `DLDBSearchList`. Each entry has `DbName`,
`GUID`, and `SubserviceType` fields. The `DbName` must reference the exact
`.keychain-db` file — symlinks to `.keychain` don't work on macOS 26.

To remove a locked keychain from the search list:

```bash
# List current entries
defaults read com.apple.security DLDBSearchList

# Delete entry at index N (0-based)
/usr/libexec/PlistBuddy -c "Delete :DLDBSearchList:N" ~/Library/Preferences/com.apple.security.plist
```

### References

- `references/briefweaver-soopbar-keychain-recovery.md` — Full session trace
  of BriefWeaverBar and SOOPBar keychain recovery, including process trace,
  keychain locations, search list manipulation, and what worked vs didn't.
- `references/electron-builder-temp-keychain-macos26.md` — Session evidence
  of electron-builder temp keychain failure on macOS 26. CSC_LINK + p12
  export approach tested and failed; ad-hoc signing is the reliable fallback.

## Pitfalls

1. **macOS 26 `security` CLI broken**: `list-keychains -d user -s` runs but
   doesn't change the search list. Use `defaults write com.apple.security`
   ## Pitfalls

   1. **macOS 26 `security` CLI broken**: `list-keychains -d user -s` runs but
      doesn't change the search list. Use `defaults write com.apple.security`
      or PlistBuddy for search-list changes.
   2. **`security import` needs `-x`**: Without `-x` on macOS 26, PKCS12
      imports appear successful but codesign reports "no identity found."
   3. **`security find-identity` needs explicit keychain path**: On macOS 26,
      `security find-identity -v` returns 0 identities even when valid ones
      exist. Always pass the keychain path explicitly.
   4. **`certtool` stores keys as generic items**: On macOS 26, keys from
      `certtool c` are class 0x00000010 (generic), not proper private keys.
      codesign can't use them. Prefer the openssl + PKCS12 import approach.
   5. **Keychain search list persistence**: Changes to `com.apple.security.plist`
      DLDBSearchList may require `sudo killall -HUP securityd` to take effect.
   6. **Custom keychain password mismatch**: macOS may prompt for the user's
      login password instead of the keychain's own password during unlock.
      The `.keychain.pass` file has the actual keychain password.
   7. **Ad-hoc signing is always available**: `codesign --sign -` requires no
      certificate and works for all local development. Hermes CLI uses it
      automatically after electron-builder.
   8. **CSC_LINK / CSC_NAME with electron-builder temp keychains (macOS 26)**:
      When electron-builder is given CSC_LINK (p12) or CSC_NAME, it creates a
      temporary keychain at `/var/folders/.../temp.keychain`, imports the cert,
      then runs `codesign --sign <identity> --keychain <temp-keychain>`. On
      macOS 26, codesign consistently fails with "no identity found" against
      these temp keychains even when the cert imported successfully. The
      certificate IS valid and usable (verified via security find-identity
      against the login keychain), but electron-builder's temp-keychain
      approach is broken on this OS version. CSC_KEYCHAIN pointing to the login
      keychain may work but has not been confirmed. Until macOS patches this,
      ad-hoc signing is the reliable option for local builds.
8. **Hermes CLI post-build override**: The `_desktop_macos_relaunch_fixup`
   function (in `hermes_cli/main.py`) runs `codesign --force --deep --sign -`
   after every `hermes desktop` build, silently replacing electron-builder's
   signature with ad-hoc. The guard (`CSC_LINK` or `APPLE_SIGNING_IDENTITY`
   set) prevents this, so pass `CSC_LINK` when building with a real cert.
