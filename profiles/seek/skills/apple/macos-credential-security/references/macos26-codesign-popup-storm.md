# Codesign popup storm — full diagnostic session (macOS 26)

Session date: 8 June 2026. User encountered repeated keychain unlock popups from codesign.

## Process chain discovered

```
zsh (ttys026)
  └─ hermes -p designer update
      └─ hermes desktop --build-only
          └─ electron-builder --dir
              └─ codesign --sign "BriefWeaverBar Local Code Signing" --force ...
```

The `hermes update` command triggered a full desktop rebuild including electron-builder codesigning.

## Keychain search list (com.apple.security.plist)

The real codesign keychain search list lives in `~/Library/Preferences/com.apple.security.plist` under `DLDBSearchList`:

```bash
defaults read com.apple.security
```

On macOS 26, `security list-keychains -d user -s` returns exit 0 but does NOT modify the search list. The plist must be edited directly.

## Agent-created custom keychains

Found at:
```
~/Library/Application Support/brief-weaver-menubar/signing/BriefWeaverBar.keychain-db
~/Library/Application Support/soop-menubar/signing/SOOPBar.keychain-db
```

Each has companion `.pass` and `.p12.pass` files containing base64-encoded random passwords:

```bash
cat ~/Library/Application\ Support/brief-weaver-menubar/signing/BriefWeaverBar.keychain.pass
# jpsFsc6fo+1Z5NNaX+XCW6yK/dU8cBREUMbMb0VzMuM16EQPvPoEO36M6bCx1EMS
```

These passwords work directly with `security unlock-keychain -p "$(cat <file>)"`.

## Working fix path

1. **Disable codesign in electron-builder** (immediate):
   ```bash
   # Patch apps/desktop/package.json — add to "builder" script:
   "builder": "cross-env CSC_IDENTITY_AUTO_DISCOVERY=false NODE_OPTIONS=--max-old-space-size=16384 electron-builder"
   ```

2. **Kill stuck build chain** (trace parent process first):
   ```bash
   ps aux | grep "hermes.*desktop"
   # Kill from top-level down to prevent re-spawning
   kill -9 <top-pid>
   ```

3. **Ad-hoc codesign still works** (Hermes does this automatically):
   ```bash
   codesign --sign - <binary>  # dash = ad-hoc, no identity needed
   ```

## Working `security import -x` for valid identities

```bash
# Generate key + cert
openssl req -new -x509 -days 3650 -config /tmp/conf -newkey rsa:2048 -nodes \
  -keyout /tmp/key -out /tmp/cert

# Bundle into PKCS12 with password
openssl pkcs12 -export -in /tmp/cert -inkey /tmp/key -out /tmp/bundle.p12 -passout pass:hermes

# Import with -x flag (CRITICAL — without this, private key doesn't associate)
security import /tmp/bundle.p12 -k <keychain> -P hermes -T /usr/bin/codesign -x

# Verify
security find-identity -v -p codesigning <keychain>
```

**Without `-x`:** certificate imports but `security find-identity` shows 0 valid identities.
**With `-x`:** certificate + private key import correctly, 1 valid identity found.

## Failed approaches

- `certtool c` — stores key as generic item, codesign can't find it
- `security create-keypair` — no corresponding `create-certificate` command
- `security list-keychains -d user -s` — silently fails on macOS 26
- `security default-keychain -s` — silently fails
- Direct /etc/hosts DNSDish block manipulation with PlistBuddy — requires sudo
