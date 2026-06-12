# DNSDish Menu Bar Icon — Session Notes

2026-05-22. Tried ~15 approaches before landing on simplified SVGs.

## What Worked

- Simplified single-path SVGs with viewBox matching the target size
- `isTemplate = true` (let macOS handle light/dark)
- Bundled via SPM resources, copied into dist .app
- File-based token fallback (`~/Library/Application Support/dnsdish/.token`)
  instead of keychain (sandbox issue)

## What Didn't Work

- Complex Pixelmator SVGs (97 paths, 512x512) → template mode = blob
- Programmatic NSBezierPath drawing → finger looked like microphone
- Inline SVG strings → hard to tune visually
- NSStatusBar approach → icon didn't appear (resource bundle not copied)
- `security` CLI from within Hermes terminal → sandbox keychain mismatch
- qlmanage SVG→PNG conversion → hung indefinitely

## Project Paths

- Source: `/Users/max/Documents/Code/DNSdish/`
- Icons: `Sources/DNSDishCore/Resources/dish-left.svg`, `dish-right.svg`, `finger-up.svg`
- Dist: `dist/DNSDish.app`
- Token file: `~/Library/Application Support/dnsdish/.token`
- Service register: `dns.a0k.dev` (Cloudflare Worker)

## Build & Deploy

```bash
cd /Users/max/Documents/Code/DNSdish
swift build -c release
cp .build/arm64-apple-macosx/release/DNSDish dist/DNSDish.app/Contents/MacOS/
cp -R .build/arm64-apple-macosx/release/dnsdish_DNSDishCore.bundle dist/DNSDish.app/Contents/Resources/
cp Sources/DNSDishCore/Resources/*.svg dist/DNSDish.app/Contents/Resources/
pkill -x DNSDish; open dist/DNSDish.app
```

## Keychain Token (file fallback)

```bash
mkdir -p ~/Library/Application\ Support/dnsdish
echo -n "TOKEN" > ~/Library/Application\ Support/dnsdish/.token
chmod 600 ~/Library/Application\ Support/dnsdish/.token
```
