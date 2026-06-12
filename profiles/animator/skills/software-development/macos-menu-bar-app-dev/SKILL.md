---
name: macos-menu-bar-app-dev
description: Develop macOS menu bar apps with Swift/SwiftUI. SVG icon rendering, SPM resource bundling, MenuBarExtra vs NSStatusBar tradeoffs, keychain fallbacks, icon animation. Use when building or debugging menu bar app icons, status items, or resource loading.
version: 1.0.0
metadata:
  hermes:
    tags: [macOS, Swift, SwiftUI, menu-bar, icons, SPM]
    related_skills: [macos-computer-use]
---

# macOS Menu Bar App Development

Patterns and pitfalls for building macOS menu bar apps with Swift and SwiftUI.

## SVG Icons at Menu Bar Size

Menu bar icons are tiny (18-22px tall). Complex SVGs designed at larger sizes
will NOT render well.

### Template Mode

`NSImage.isTemplate = true` makes macOS treat the image as a mask — black
pixels become the system foreground color, adapting to light/dark mode.
This is ideal for menu bar icons BUT only works with SIMPLE SVGs.

**Pitfall: Complex Pixelmator SVGs + template mode = blob.**
Multi-path SVGs with shading, strokes, opacity, and overlapping shapes
collapse into an unrecognisable silhouette when templated. A 512x512
Pixelmator SVG with 97 paths scaled to 22x18 will look like "a bison"
or "spray can head" or "explosion."

**Fix:** Export simplified single-path SVGs with only `fill="#000"` and
no strokes/opacity/gradients. The SVG should have exactly one `<path>`
element. viewBox should match the target size (22x18).

### Template vs Non-Template

| Mode | Light/Dark adaptive | Complex SVGs work |
|------|---------------------|-------------------|
| `isTemplate = true` | Yes | No (blob) |
| `isTemplate = false` | No (fixed colors) | Yes |

If you must use a complex SVG, set `isTemplate = false` and provide
separate light/dark variants (e.g., `icon.svg` and `icon-wht.svg`).

## MenuBarExtra vs NSStatusBar

Two approaches for menu bar apps:

### MenuBarExtra (SwiftUI, simpler)
```swift
MenuBarExtra {
    ContentView()
} label: {
    Image(nsImage: icon)
}
.menuBarExtraStyle(.window)
```
- Pros: Pure SwiftUI, simpler setup
- Cons: Less control over status item, Settings scene may not work via cmd+,
- The label view updates reactively via snapshot

### NSStatusBar (AppKit, more control)
```swift
let item = NSStatusBar.system.statusItem(withLength: .variableLength)
item.button?.image = icon
item.button?.action = #selector(toggleMenu)
```
- Pros: Full control, Settings works, popover/floating window flexibility
- Cons: Manual window management, timer-based icon polling

**Recommendation:** Start with MenuBarExtra. Switch to NSStatusBar if
you need cmd+, Settings access or floating window behaviour (SOOPBar pattern).

## SPM Resource Bundling

Resources must be INSIDE the target's source directory:

```
Sources/DNSDishCore/Resources/dish-left.svg
```

Package.swift:
```swift
.target(
    name: "DNSDishCore",
    path: "Sources/DNSDishCore",
    resources: [
        .copy("Resources/dish-left.svg"),
    ]
),
```

### The Dist Copy Problem

When building for distribution (copying only the binary to an app bundle),
the resource bundle (`dnsdish_DNSDishCore.bundle`) must ALSO be copied:

```bash
cp -R .build/release/dnsdish_DNSDishCore.bundle dist/App.app/Contents/Resources/
cp Sources/DNSDishCore/Resources/*.svg dist/App.app/Contents/Resources/
```

Load with multiple fallback paths:
```swift
let urls = [
    Bundle.main.url(forResource: name, withExtension: "svg"),
    Bundle.main.url(forResource: name, withExtension: "svg",
                    subdirectory: "dnsdish_DNSDishCore.bundle"),
]
```

## Keychain from Sandboxed Contexts

The `security` CLI and `SecItemAdd` look for the keychain at `~/Library/Keychains/`.
When running inside Hermes' sandboxed terminal, `~` resolves to the profile home
(`~/.hermes/profiles/seek/home/`), which has no keychain. Keychain operations
fail silently or with "authorization canceled."

**Workaround #1 (Swift):** File-based token fallback.
```swift
func read() throws -> String? {
    if let token = try? keychainRead() { return token }
    // Fallback
    return try? String(contentsOf: tokenFileURL)
}
```

Write tokens directly:
```bash
mkdir -p ~/Library/Application\\ Support/dnsdish
echo -n "TOKEN" > ~/Library/Application\\ Support/dnsdish/.token
chmod 600 ~/Library/Application\\ Support/dnsdish/.token
```

**Workaround #2 (Python keyring, Hermes context):**
The `keyring` library's macOS backend (keyring.backends.macOS.Keyring) searches
the default keychain. When Hermes sandbox sets a fake $HOME, the default keychain
is the System keychain, not the user's login keychain. Token stored in the login
keychain via `security add-generic-password -w "TOKEN" ~/Library/Keychains/login.keychain-db`
won't be found by the Hermes Python process.

Fix: install `keyrings.alt` and use the plaintext file backend:
```bash
pip install keyrings.alt
# Then at runtime, set env var or call in code:
os.environ["PYTHON_KEYRING_BACKEND"] = "keyrings.alt.file.PlaintextKeyring"
keyring.set_password("auth-dish", "BW_ACCESS_TOKEN", token)
```

This stores in `~/.local/share/python_keyring/` (which the sandbox CAN reach).
The env var can also be set in the profile's `.env` file so all keyring calls
use the plaintext backend by default.

**Workaround #3 (security CLI with explicit keychain path):**
Store on the login keychain explicitly, then set it as the default keychain:
```bash
security add-generic-password -a "ACCOUNT" -s "SERVICE" -w "TOKEN" \
  -A -U /Users/max/Library/Keychains/login.keychain-db
security default-keychain -s /Users/max/Library/Keychains/login.keychain-db
```
This works from the terminal but the keyring library will still ignore the
login keychain (known issue keyring#623). Option #2 (plaintext backend) is
more reliable for Hermes context.

## Icon Animation

For alternating icons (thinking/updating state), use a Timer:

```swift
@State private var thinkingFrame = false
@State private var timer: Timer?

timer = Timer.scheduledTimer(withTimeInterval: 0.5, repeats: true) { _ in
    thinkingFrame.toggle()
}
```

Render: `thinkingFrame ? rightIcon : leftIcon`

Clean up: `timer?.invalidate()` when state changes.

## Pitfalls

- **Multi-monitor popover positioning is delicate.** A menu bar popover that appears on the user's active display can behave unexpectedly across three monitors. "Follow user across screens" can trap the popover in an unreachable position on the third display. Always test with the user's actual multi-monitor layout. Default to the main display's menu bar unless testing shows otherwise.
- **Right-click requires NSStatusItem.** MenuBarExtra (SwiftUI) provides left-click popover only. For reliable right-click context menu behaviour ("Open Studio" / "Quit"), you must use AppKit NSStatusItem. Transitioning between them changes the entire window management pattern.
- **Keychain access from Hermes sandbox.** The `keyring` library's macOS backend searches the System keychain when $HOME is overridden by the sandbox. Tokens stored in the login keychain won't be found. Use the plaintext keyring backend (`keyrings.alt`, PYTHON_KEYRING_BACKEND env var) for reliable Hermes integration.

## Verification

- [ ] SVG exports: single path, `fill="#000"`, no strokes/opacity
- [ ] viewBox matches target size (22x18 for menu bar)
- [ ] Resources inside target directory, declared in Package.swift
- [ ] Dist app has both binary AND resource bundle copied
- [ ] Icon renders clearly at menu bar size (not a blob)
- [ ] Keychain fallback works when running from sandboxed context
