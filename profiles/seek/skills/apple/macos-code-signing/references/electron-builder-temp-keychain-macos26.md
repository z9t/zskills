# electron-builder Temp Keychain Failure on macOS 26 — Session Evidence

Date: 11 June 2026
Profiles: seek
Cert: "Hermes Dev" (EE5332898A228C06D83EB4337C9ABEC2D6C7DC72) in login keychain

## Cert Verification (successful)

```
$ security find-identity -v -p codesigning /Users/max/Library/Keychains/login.keychain-db
1) EE5332898A228C06D83EB4337C9ABEC2D6C7DC72 "Hermes Dev"
```

## P12 Export (successful)

```
$ security export -k login.keychain-db -t identities -f pkcs12 -o /tmp/hermes-dev.p12 -P "pass"
...2415 bytes written to /tmp/hermes-dev.p12

$ security import /tmp/hermes-dev.p12 -k /tmp/test.keychain -P pass -T /usr/bin/codesign -x
1 identity imported.
  1) EE5332898A228C06D83EB4337C9ABEC2D6C7DC72 "Hermes Dev"
```

## CSC_NAME Attempt (fell back to ad-hoc)

electron-builder ignored CSC_NAME on macOS 26 — keychain discovery broken:

```
$ CSC_NAME="Hermes Dev" hermes desktop --build-only --force-build
  • falling back to ad-hoc signature for macOS application code signing
  • signing  identityName=- identityHash=none
```

## CSC_LINK Attempt (temp keychain failure)

electron-builder found the cert but codesign failed inside temp keychain:

```
$ CSC_LINK=/tmp/hermes-dev.p12 CSC_KEY_PASSWORD=pass hermes desktop --build-only --force-build
  • signing  identityName=Hermes Dev identityHash=EE5332898A...
  ⨯ Command failed: codesign --sign Hermes Dev --force --keychain 
    /var/folders/lw/.../43dccec...keychain --timestamp --options runtime 
    --entitlements electron/entitlements.mac.inherit.plist 
    .../Electron Framework.framework/.../locale.pak
  Hermes Dev: no identity found
```

The temp keychain is created by electron-builder at packaging time. The cert
imports successfully but `codesign --keychain <temp>` can't find it on macOS 26.

## Outcome

Ad-hoc signing (`codesign --sign -`) works for local use. The "Hermes Dev" cert
is valid but unusable through electron-builder's signing flow on macOS 26. The
Hermes CLI post-build step (line 5080 in hermes_cli/main.py) applies ad-hoc
signing as a fixup when CSC_LINK/APPLE_SIGNING_IDENTITY are not set.
