---
name: macos-menu-bar-app
description: Build macOS menu bar apps (Swift/SwiftUI) — NSStatusBar icons, bundled SVG templates, keychain sandbox workarounds, and SPM build cycles. Use when building, fixing icons for, or debugging a menu bar app.
version: 1.0.0
metadata:
  hermes:
    tags: [macos, menu-bar, swift, swiftui, appkit, icons, svg]
---

# macOS Menu Bar App

## auth-dish / Pidge handoff reference

For agent-to-agent SwiftUI implementation handoffs that start from designer Excalidraw payloads and animator reviews, see `references/auth-dish-pidge-menu-bar-handoff.md`. It captures the current Pidge command requirements (`receive --by`, `complete --by --summary`), expected output payloads, and auth-dish-specific security/accessibility pitfalls. Development

Patterns that work for building macOS menu bar apps in Swift/SwiftUI. Distilled
from DNSdish and SOOPBar builds on this machine.

## When to Use

- Building a new menu bar app
- Fixing menu bar icon rendering (blurry, blobby, wrong size)
- Setting up token/key storage that works from both the app and CLI
- Choosing between `MenuBarExtra` (SwiftUI) and `NSStatusBar` (AppKit)

For hardware-backed menu bar control surfaces (MIDI/HID controllers, local agent/window selection, dictation hooks, state-to-LED renderers), see `references/hardware-control-surface-apps.md` and `references/apc-swarmdeck-controller-patterns.md`. The APC/SwarmDeck reference captures original APC MINI LED limitations, real-audio-only EQ rules, AI-output-only voice meters, iTerm/Hermes session selector patterns, and the Workbench/menu-bar split.

For projects that pair a menu-bar/controller app with a visual web workbench, ACP/Pidge routing, or compact widget/native-app surfaces, see `references/controller-workbench-split.md`. Keep native device/control code behind contracts instead of coupling it directly to the web UI. For the SwarmDeck/APC MINI lesson on splitting a native controller app from a web workbench via contracts, LED velocity sweeps, and non-RGB controller caveats, see `references/swarmdeck-hardware-control-surface-patterns.md`. For the generic three-part split — web workbench, hardware deck/controller surface, and menu-bar host — see `references/controller-workbench-menu-bar-split.md`.

## Menu Bar Icons — The Pattern That Works

**Use simplified single-path SVGs at the exact display size. Both `MenuBarExtra` (SwiftUI) and `NSStatusBar` (AppKit) work — but `MenuBarExtra` is more forgiving about bundling.**

Complex SVGs (multi-path, strokes, opacity layers) rendered as template images
at menu bar size produce unrecognisable blobs. Single-path, single-color SVGs
at exactly the display size render cleanly.

**MenuBarExtra vs NSStatusBar:** MenuBarExtra showed icons consistently even
with imperfect bundling. NSStatusBar required the resource bundle to be
copied into the `.app` at exactly the right path, and still didn't appear
when that was wrong. Prefer MenuBarExtra for reliability, especially during
development.

**Right-click context menu is a hard requirement.** MenuBarExtra's
`contextMenu` modifier does NOT provide reliable right-click behavior from the
menu bar icon itself. If right-click → Open Studio / Quit is required, you
MUST use AppKit `NSStatusItem` with a custom button and menu. Do not try to
work around this with MenuBarExtra — it will not work.

Trade-off: NSStatusItem is more fragile for icon bundling but gives full
control over left-click popover + right-click context menu. MenuBarExtra is
simpler but limited to left-click popovers only.

**Multi-monitor positioning is delicate.** `MenuBarExtra` popover location
tracks the screen the menu bar icon is on, which is correct. But explicit
window/panel positioning can cause issues when the user moves between
displays. Test popover/panel placement on every display configuration. The
"follow user across screens" behavior is useful but can also trap the window
in an unreachable position.

**Icon state language works well.** Using different emoji characters for
different app states (e.g. empty / has content / active) is a clean pattern
that renders reliably at menu bar size. Define the state set before building
the UI.

**Dictation integration.** macOS dictation can be triggered from code via
`startDictation:` on the first responder. A microphone button with subtle
red/active-state feedback works. Toggle behavior (start/stop on second press)
is platform-sensitive and needs verification per macOS version.

### Recipe

1. Create a simplified SVG at the exact display size (e.g. 22×18 viewBox):
   ```xml
   <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 22 18">
     <path fill="#000" d="..."/>  <!-- single path, black fill only -->
   </svg>
   ```

2. Bundle the SVG as a resource in Package.swift AND copy directly into `.app` Resources as fallback:
   ```swift
   .target(name: "MyCore", path: "Sources/MyCore",
       resources: [.copy("Resources/icon.svg")])
   ```
   ```bash
   cp Sources/MyCore/Resources/*.svg dist/MyApp.app/Contents/Resources/
   cp -R .build/arm64-apple-macosx/release/myapp_MyCore.bundle dist/MyApp.app/Contents/Resources/
   ```

3. Load with fallback chain (most forgiving):
   ```swift
   func loadIcon(named name: String) -> NSImage? {
       let urls = [
           Bundle.main.url(forResource: name, withExtension: "svg"),
           Bundle.main.url(forResource: name, withExtension: "svg", subdirectory: "MyApp_MyCore.bundle"),
           Bundle.module.url(forResource: name, withExtension: "svg", subdirectory: "Resources"),
       ]
       for url in urls {
           if let url, let image = NSImage(contentsOf: url) {
               image.isTemplate = true
               image.size = NSSize(width: 22, height: 18)
               return image
           }
       }
       return nil  // fallback: show text label
   }
   ```

4. MenuBarExtra approach (recommended for reliability):
   ```swift
   MenuBarExtra {
       MyMenuView(model: model)
   } label: {
       MyMenuBarLabel(snapshot: model.snapshot)
   }
   .menuBarExtraStyle(.window)
   ```

### Settings Access in Menu Bar Apps

Menu bar apps use `NSApp.setActivationPolicy(.accessory)` — they don't appear
in the Dock. Settings windows need explicit wiring:

```swift
func applicationDidFinishLaunching(_ notification: Notification) {
    NSApp.setActivationPolicy(.accessory)
    setupAppMenu()  // ← Required for cmd+, to work
}

private func setupAppMenu() {
    let mainMenu = NSMenu()
    let appMenu = NSMenu()
    appMenu.addItem(NSMenuItem(title: "Settings...", action: #selector(openSettings), keyEquivalent: ","))
    appMenu.addItem(NSMenuItem.separator())
    appMenu.addItem(NSMenuItem(title: "Quit", action: #selector(quitApp), keyEquivalent: "q"))
    mainMenu.addItem(NSMenuItem().appending(submenu: appMenu))
    NSApp.mainMenu = mainMenu
}

@objc private func openSettings() {
    NSApp.sendAction(Selector(("showSettingsWindow:")), to: nil, from: nil)
    NSApp.activate(ignoringOtherApps: true)  // Required for accessory apps
}
```

### Animated Icons

Swap `button.image` on a Timer:
```swift
Timer.scheduledTimer(withTimeInterval: 0.5, repeats: true) { _ in
    Task { @MainActor in
        button.image = frame ? iconA : iconB
    }
}
```

### Common Failure: Complex SVGs as Templates

Complex SVGs (97+ paths, strokes, fills, opacity, multiple colors) look like
blobs/bisons/microphones when `isTemplate = true`. The fix is NOT to remove
`isTemplate` — that breaks light/dark mode. The fix is to create simplified
single-path SVGs at the exact display viewBox.

Reference: `references/menu-bar-icon-svg-examples.md`

## Keychain Sandbox — Hermes Terminal Can't See Real Keychain

The `security` CLI running inside Hermes resolves `~` to the Hermes profile
home, not the real user home. Keychain operations fail with "The specified
keychain could not be found" or "authorization was canceled by the user."

### Workaround: File-Based Token Fallback

Add a file fallback to the token store:

```swift
func read() throws -> String? {
    // Try keychain first
    if let token = try? keychainRead(), !(token ?? "").isEmpty { return token }
    // Fallback: read from file
    if let data = try? Data(contentsOf: tokenFileURL),
       let token = String(data: data, encoding: .utf8)?.trimmingCharacters(in: .whitespacesAndNewlines),
       !token.isEmpty { return token }
    return nil
}
```

Store the token at `~/Library/Application Support/<app>/.token` with mode 0600.
Write it from outside Hermes (normal terminal):
```bash
mkdir -p ~/Library/Application\ Support/<app>
echo -n "token-value" > ~/Library/Application\ Support/<app>/.token
chmod 600 ~/Library/Application\ Support/<app>/.token
```

## Build and Deploy Cycle

For SPM menu bar apps on this machine (DNSdish at `~/Documents/Code/DNSdish/`,
SOOPBar at `~/Documents/Code/soop/soop-bar/`):

```bash
cd /path/to/project
swift build -c release
pkill -x AppName
cp .build/arm64-apple-macosx/release/AppName dist/AppName.app/Contents/MacOS/AppName
open dist/AppName.app
```

The dist bundle contains all three binaries (main app, hosts helper,
privileged daemon) in `Contents/MacOS/`.

## Pitfalls

1. **MenuBarExtra doesn't handle complex icons well.** Prefer NSStatusBar for
   icon-critical apps. MenuBarExtra is fine for text-only or SF Symbol labels.

2. **SPM resources must be inside the target source directory.** You cannot
   reference `../../assets/` from Package.swift. Copy resources into
   `Sources/<Target>/Resources/` first.

3. **`NSApp.setActivationPolicy(.accessory)` is required** for menu-bar-only
   apps. Without it, the app appears in the Dock.

4. **Settings scene needs explicit activation.** When opening Settings from a
   popover button, call `NSApp.activate(ignoringOtherApps: true)` to bring
   the window forward.

5. **StateObject init timing.** When passing a model to both `@StateObject`
   and `AppDelegate`, set `AppDelegate.model = appModel` in the App's `init()`,
   not in `applicationDidFinishLaunching` — the delegate adaptor may not
   have the model yet when the body is first evaluated.
