---
name: menubar-app-icon
description: Render clean macOS menu bar icons — emoji font rendering, SVG template requirements, SPM resource bundling, NSStatusBar vs MenuBarExtra tradeoffs. Use when building or fixing a macOS menu bar app icon.
version: 1.0.0
metadata:
  hermes:
    tags: [macos, menubar, icon, swiftui, appkit, svg, template, spm]
---

# macOS Menu Bar Icon Rendering

Getting a menu bar app icon right requires understanding template images, SVG
constraints, and the two competing APIs (MenuBarExtra vs NSStatusBar).

## Preferred approach: emoji or font glyph

The simplest reliable approach is rendering a character from an installed font
as a template image. This is what SOOPBar does with their "S" from Fraunces.

```swift
private func emojiToImage(_ emoji: String, size: NSSize) -> NSImage {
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

    let strSize = string.size()
    let x = (size.width - strSize.width) / 2
    let y = (size.height - strSize.height) / 2
    string.draw(at: NSPoint(x: x, y: y))

    return image
}
```

Template mode handles light/dark mode automatically — the black pixels become
the system's menu bar text color in both appearances.

## SVG approach (only for simple SVGs)

SVGs work as template images ONLY when they are:
- **Single-path or few simple paths** — no overlapping shading, no gradients
- **Single fill color** (`fill="#000"`) — no strokes mixed with fills
- **Optimised for the target size** — viewBox matching the actual menu bar dimensions (22x18, 18x18, etc.)

**SVGs that WILL NOT work as templates:**
- Pixelmator/Illustrator exports with shading layers, opacity, multiple stroke colors
- Complex multi-path designs with 50+ path elements
- 512x512 SVGs scaled to 22x18 — the detail collapses into a blob

When template mode is applied to a complex SVG, all non-transparent pixels
become a single color silhouette — any overlapping shading paths create an
unrecognizable blob.

## SPM resource bundling

Menu bar SVGs must be bundled with the app. In Package.swift:

```swift
.target(
    name: "MyCore",
    path: "Sources/MyCore",
    resources: [
        .copy("Resources/icon.svg"),
    ]
),
```

Access at runtime:
```swift
Bundle.main.url(forResource: "icon", withExtension: "svg")
```

**Pitfall:** `Bundle.module` works for library targets but the executable's
`Bundle.main` is the safer choice. SPM caches resource bundles — changing
only resource files won't trigger a rebuild. Force rebuild by deleting
`.build/<arch>/release/<Target>.bundle` or by touching a `.swift` source file.

Also: the resource bundle must be copied into the `.app` bundle at
`Contents/Resources/`. SPM places it next to the binary during build,
but manual app bundling (for `dist/` folders) must copy it explicitly.

## NSStatusBar vs MenuBarExtra

| | NSStatusBar | MenuBarExtra |
|---|---|---|
| Icon rendering | `button.image` (NSImage) — reliable | SwiftUI View in label closure — less proven |
| Menu/popover | NSPanel or popover — manual positioning | Automatic `.menuBarExtraStyle(.window)` |
| Settings access | Works via app menu (cmd+,) | Settings scene may not respond without explicit app menu |
| App lifecycle | Custom AppDelegate | `@NSApplicationDelegateAdaptor` |

**Use NSStatusBar when** icon rendering reliability matters (it uses
`NSStatusBarButton.image` directly, the same API system icons use).

**Use MenuBarExtra when** you want a simpler SwiftUI-native setup and
icon rendering is straightforward (emoji or very simple template SVGs).

For either approach, set `NSApp.setActivationPolicy(.accessory)` in
`applicationDidFinishLaunching` to hide the Dock icon.

## Settings window in menu bar apps

For `MenuBarExtra` apps, the `Settings { ... }` scene may not respond to
`cmd+,` or `showSettingsWindow:`. Fix by adding an explicit app menu:

```swift
func applicationDidFinishLaunching(_ notification: Notification) {
    NSApp.setActivationPolicy(.accessory)
    let mainMenu = NSMenu()
    let appMenu = NSMenu()
    appMenu.addItem(NSMenuItem(title: "Settings...", action: #selector(openSettings), keyEquivalent: ","))
    appMenu.addItem(NSMenuItem.separator())
    appMenu.addItem(NSMenuItem(title: "Quit", action: #selector(quitApp), keyEquivalent: "q"))
    let appItem = NSMenuItem(); appItem.submenu = appMenu
    mainMenu.addItem(appItem)
    NSApp.mainMenu = mainMenu
}

@objc private func openSettings() {
    NSApp.sendAction(Selector(("showSettingsWindow:")), to: nil, from: nil)
    NSApp.activate(ignoringOtherApps: true)
}
```

## Keychain access from Hermes terminal

The Hermes terminal sandbox resolves `~` to the profile home, not the macOS
user home. The `security` CLI cannot access the real login keychain from
inside Hermes. When deploying tokens to keychain during a session, either ask
the user to run the command in a normal Terminal, or add a file-based fallback
to the app's credential store.
