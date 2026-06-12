# Menu Bar Icon Patterns for macOS Apps

Lessons from SOOPBar + DNSdish menu bar development.

## SVG vs programmatic drawing

**Use simplified SVGs**, not programmatic NSBezierPath. Complex shapes at 18x22px are nearly impossible to get right programmatically. The SOOPBar pattern:

1. Create single-path, single-color SVGs designed for ~22x18px
2. Embed as string literals in Swift (see SOOPBrandIcons.swift)
3. Load via `NSImage(data: Data(svg.utf8))`, set `isTemplate = true`
4. Size to `NSSize(width: 22, height: 18)` for menu bar fit

## Pitfalls

- **Complex SVGs + isTemplate**: 97-path SVGs with strokes, opacity, and multiple colors become an unrecognizable blob when template-rendered. Must simplify to single path, single color.
- **Programmatic finger/pointing shapes**: Extremely hard to get right at 18px. The "finger up" icon kept looking like a microphone across multiple attempts. Use SVG.
- **Too-large icons**: Menu bar icons should be 22x18 maximum. 32x32 or larger looks oversized next to system icons.
- **`.foregroundStyle(.primary)` only works with template images**: Remove for non-template use, keep for template SVGs.

## Settings window access from MenuBarExtra

`MenuBarExtra` apps need explicit activation for the Settings window:

```swift
Button {
    NSApp.sendAction(Selector(("showSettingsWindow:")), to: nil, from: nil)
    NSApp.activate(ignoringOtherApps: true)
} label: {
    Label("Settings", systemImage: "gearshape")
}
```

Without `NSApp.activate`, the Settings window opens behind other windows and appears unresponsive.

## Keychain from sandboxed Hermes terminal

The `security` CLI in Hermes's terminal sandbox cannot access the real user keychain (`~` resolves to profile home). For keychain operations that need the real user keychain, run them from a regular Terminal window, or add a file-based fallback to the app (e.g. `TokenStore` reading from `~/.token` as fallback when keychain fails).
