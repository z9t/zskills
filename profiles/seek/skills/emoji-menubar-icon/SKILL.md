---
name: emoji-menubar-icon
description: Render emoji characters as macOS menu bar icons using NSImage template rendering. Use when building menu bar apps that need simple, clean icons without SVG complexity — same approach SOOPBar uses with fonts, but with emoji. Covers SwiftUI MenuBarExtra and AppKit NSStatusBar paths. Includes a comprehensive failure log of approaches that don't work at menu bar size.
version: 1.1.0
platforms: [macos]
metadata:
  hermes:
    tags: [macos, menubar, swift, emoji, icon, template]
---

# Emoji Menu Bar Icon

Render any emoji character as a clean, template-mode macOS menu bar icon.
Eliminates SVG scaling issues entirely — the system font handles rendering.

## When to Use

- Building a macOS menu bar app (SwiftUI or AppKit)
- Need a simple recognisable icon (📡, ⚙️, 🔒, ☝️)
- SVGs are causing rendering problems at menu bar size
- Want automatic light/dark mode adaptation
- Multi-state icons (normal, thinking, error, pulse)

## What NOT to Do (Failure Log)

Documented from the DNSdish icon build. Full detail at `references/icon-failures.md`. These approaches all failed at 18-22px
menu bar size. Do not repeat them.

### ❌ Complex SVGs as template images
Loading a 512×512 SVG with 97 paths (shading, strokes, opacity layers) and
setting `isTemplate = true` at 22×18 produces an unrecognizable silhouette.
Template mode flattens all non-transparent pixels to single color — overlapping
paths create a solid mass. Works for simple single-path SVGs only.

### ❌ Complex SVGs without template mode  
Without `isTemplate`, the SVG renders in its native colors. But complex shading
paths designed for large sizes become muddy blobs when scaled to 18px.
Anti-aliasing can't resolve fine detail at that size. Also doesn't adapt to
light/dark mode.

### ❌ Rasterizing SVGs via qlmanage
`qlmanage -t -s 44` for thumbnail generation is unreliable in automation —
hangs, produces no output, or generates files at wrong paths. Not suitable
for build pipelines.

### ❌ Programmatic NSBezierPath drawing
Hand-coding complex icon shapes at 18×18 in AppKit is extremely difficult.
Dish antennas become "spray cans," fingers become "microphones." The visual
result rarely matches the intended design. Only suitable for extremely simple
geometric shapes (circles, squares).

### ❌ Pixelmator exports for template icons
Pixelmator always includes complex shading/blending paths in SVG exports,
even at small sizes. Not suitable for single-color template rendering.
Use Figma, Sketch, or a text editor for template SVGs.

### ❌ Embedding hand-drawn SVGs as code strings
Writing `<svg>` strings by hand without design tools produces shapes that
don't match the intended icon. Leave icon design to designers.

## What DOES Work

### ✅ Emoji via NSAttributedString (this skill's core)
Simple, reliable, adapts to light/dark mode, works at any size.
See Core Pattern below.

### ✅ Simple single-path SVGs loaded from bundle
Like SOOPBar does — `NSImage(contentsOf: bundleURL)` → `isTemplate = true`.
SVG must be: single path, `fill="#000"`, no strokes, no opacity, designed
at target size. ViewBox should match target dimensions exactly (e.g. 22×18).

### ✅ SF Symbols (if available)
`Image(systemName:)` for standard icons. Limited to Apple's icon set.

## Core Pattern — Emoji

```swift
func emojiToImage(_ emoji: String, size: NSSize) -> NSImage {
    let image = NSImage(size: size)
    image.lockFocusFlipped(true)
    defer { image.unlockFocus(); image.isTemplate = true }

    let fontSize: CGFloat = size.height * 0.85
    let font = NSFont.systemFont(ofSize: fontSize)

    let attrs: [NSAttributedString.Key: Any] = [
        .font: font,
        .foregroundColor: NSColor.black
    ]
    let string = NSAttributedString(string: emoji, attributes: attrs)

    // Center in frame
    let strSize = string.size()
    let x = (size.width - strSize.width) / 2
    let y = (size.height - strSize.height) / 2
    string.draw(at: NSPoint(x: x, y: y))

    return image
}
```

Key points:
- `image.isTemplate = true` — macOS automatically inverts colors for dark mode
- `lockFocusFlipped(true)` — matches SwiftUI's coordinate system
- `fontSize * 0.85` — prevents clipping; emoji is slightly smaller than frame
- Black foreground colour — template mode remaps it anyway

## SwiftUI MenuBarExtra Usage

```swift
MenuBarExtra {
    MyMenuContent()
} label: {
    Image(nsImage: emojiToImage("📡", size: NSSize(width: 22, height: 18)))
        .resizable()
        .renderingMode(.template)
        .frame(width: 24, height: 18)
}
```

The `.renderingMode(.template)` modifier tells SwiftUI the NSImage is a
template even though it's already flagged as one.

## AppKit NSStatusBar Usage

```swift
let item = NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
if let button = item.button {
    button.image = emojiToImage("📡", size: NSSize(width: 22, height: 18))
    button.imagePosition = .imageOnly
    button.imageScaling = .scaleProportionallyDown
}
```

## Multi-State Icons

Use different emoji for different states. Common pattern with an enum:

```swift
enum MenuBarIconState {
    case normal
    case thinking
    case error
    case pulse     // brief error flash while core functionality works
}

func iconForState(_ state: MenuBarIconState) -> NSImage {
    let emoji: String
    switch state {
    case .normal:  emoji = "📡"
    case .error, .pulse: emoji = "☝️"
    case .thinking: emoji = "📡"  // animate via timer
    }
    return emojiToImage(emoji, size: iconSize)
}
```

## Pulsing Error State

When a non-critical feature (e.g. service register) isn't configured but core
functionality (e.g. local redirects) works, pulse the error icon briefly instead
of showing it constantly. Prevents alarm fatigue.

```swift
// In the model:
@Published var serviceRegisterPulseActive = false

func startPulseTimer() {
    Timer.scheduledTimer(withTimeInterval: 30, repeats: true) { [weak self] _ in
        Task { @MainActor in
            self?.pulseActive = true
            try? await Task.sleep(nanoseconds: 5_000_000_000)
            self?.pulseActive = false
        }
    }
}

// In snapshot computation:
if criticalError {
    state = .error          // always show
} else if nonCriticalIssue && pulseActive {
    state = .pulse          // brief flash every 30s
} else {
    state = .normal
}
```

The label view treats `.pulse` the same as `.error` (same ☝️ icon).

## Thinking/Refreshing Animation

For loading states, toggle between two emoji on a timer:

```swift
Timer.scheduledTimer(withTimeInterval: 0.4, repeats: true) { _ in
    frame.toggle()
    let emoji = frame ? "📡" : "📶"
    statusItem?.button?.image = emojiToImage(emoji, size: iconSize)
}
```

Or keep the same emoji — the state enum distinction is often enough.

## Batch Icon Rendering

When you need multiple emoji icons pre-rendered for a project (identity
icons, state icons, @1x + @2x), use the script at `scripts/render-icons.swift`.
Edit the `icons` array at the top, then:

```bash
swift scripts/render-icons.swift /path/to/output/dir/
```

Produces `<name>.png` and `<name>@2x.png` for each emoji at the standard
22×18pt menu bar size. See the dictation app icon set for a worked example
(5 identity icons + 6 state icons).

## Sizing

| Context | Recommended size | Notes |
|---|---|---|
| Menu bar icon (MenuBarExtra frame) | 24×18 | 2-4px padding around 22×18 icon |
| Menu bar icon (actual image) | 22×18 | Matches system icon height |
| Status item button (image) | 18×18 | Slightly smaller, button provides padding |
| Retina | Same values | NSImage handles @2x automatically |

## Choosing Emoji

- Test at 18px before committing — complex emoji (👨‍👩‍👧‍👦, 🏙️) become blobs
- Single-character emoji work best (📡, ☝️, ⚙️, 🔒, 🟢)
- Avoid skin tone variants at small sizes
- Noto Emoji and Apple Color Emoji render slightly differently — test on target OS

## Pitfalls

1. **Not all emoji render well at 18px.** Test at target size. Complex emoji become blobs.
2. **System font varies by macOS version.** Noto Emoji may differ from Apple Color Emoji.
3. **Emoji baseline can shift.** The centering code handles this but some emoji have unusual vertical metrics.
4. **Don't use `.renderingMode(.template)` on AppKit path.** Only needed for SwiftUI `Image` views.
5. **MenuBarExtra frame vs icon size mismatch.** Outer frame should be 2-4px larger than icon for padding.
6. **Complex SVGs with `isTemplate = true` will always fail.** Must be single-path, single-color.
7. **Pixelmator exports always include shading.** Not suitable for template icons.
8. **Programmatic drawing is harder than it looks.** Test early, abandon if shapes don't read.
9. **Can't see menu bar changes while coding.** Use the menu-mirror pattern to verify. See `references/menu-mirror-pattern.md`.
9. **SPM caches resource bundles aggressively.** When you change bundled resource files (SVGs, JSON), `swift build` may skip rebuilding the `.bundle`. Delete the bundle directory or run `swift package clean` before rebuild to force re-bundling. Symptom: binary is up-to-date but icons/content don't change.
9. **MenuBarExtra Settings scene won't open from popover.** Accessory apps using `MenuBarExtra`
   can't open `Settings { }` scenes via `showSettingsWindow:` or `cmd+,` without a manually
   constructed `NSApp.mainMenu` that includes an explicit Settings menu item. Even then it may
   not work. Workaround: add a Settings button directly in the popover footer (alongside
   Refresh and Setup). Use `NSApp.setActivationPolicy(.regular)` + `NSApp.activate(ignoringOtherApps: true)`
   before sending `showSettingsWindow:`. Still not guaranteed — test on target macOS version.
10. **App menu invisible until popover opens.** For accessory apps, the app menu (DNSDish → Settings...)
    only appears in the global menu bar AFTER the popover window gains focus. Users must click the
    menu bar icon first, then look at the top-left of the screen for the app menu.
