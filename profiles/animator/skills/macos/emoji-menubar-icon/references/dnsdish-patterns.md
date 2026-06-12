# DNSDish Patterns — Multi-State Menu Bar Icons

Patterns from the DNSdish build that extend `emoji-menubar-icon` for production use.

## MenuBarIconState Enum

Add to AppletModels.swift for multi-state icon support:

```swift
enum MenuBarIconState: String, Codable {
    case normal    // default dish
    case thinking  // animated (left-right toggle)
    case error     // constant finger-up
    case pulse     // brief error flash every N seconds
}
```

Add `menuBarIconState` to `AppletStatusSnapshot` and compute in the model:

```swift
var snapshot: AppletStatusSnapshot {
    var snap = DNSDishAdapter.snapshot(config: config, routingState: routingState)

    if helperInstallSnapshot.status != .enabled {
        snap.menuBarIconState = .error
    } else if isDiscovering || isRefreshing {
        snap.menuBarIconState = .thinking
    } else if !tokenConfigured && pulseActive {
        snap.menuBarIconState = .pulse
    } else {
        snap.menuBarIconState = .normal
    }
    return snap
}
```

## Pulse Timer (gentle nudge)

Instead of constant error icon when only secondary features are missing,
pulse the finger every 30s for 5s:

```swift
@Published var serviceRegisterPulseActive = false
private var pulseTimer: Timer?

private func startPulseTimer() {
    pulseTimer = Timer.scheduledTimer(withTimeInterval: 30, repeats: true) { [weak self] _ in
        Task { @MainActor in
            self?.serviceRegisterPulseActive = true
            try? await Task.sleep(nanoseconds: 5_000_000_000)
            self?.serviceRegisterPulseActive = false
        }
    }
}
```

## Token Storage — File Fallback

When keychain is blocked (sandbox, entitlements missing), fall back to a file.
See `/Users/max/Documents/Code/DNSdish/Sources/DNSDishCore/Services/TokenStore.swift`.

Key pattern: try keychain first, silently fall back to file:

```swift
func read() throws -> String? {
    if let token = try? keychainRead(), !token.isEmpty { return token }
    if let data = try? Data(contentsOf: tokenFileURL),
       let token = String(data: data, encoding: .utf8)?.trimmingCharacters(in: .whitespacesAndNewlines),
       !token.isEmpty { return token }
    return nil
}
```

## SPM Resource Bundling

Resources declared in Package.swift go into a `.bundle` that must be copied
into the app bundle's Resources folder:

```swift
// Package.swift
.target(name: "MyCore", resources: [.copy("Resources/icon.svg")])

// Deploy script
cp .build/release/myapp_MyCore.bundle dist/MyApp.app/Contents/Resources/
```

After changing resources: `swift package clean && swift build -c release`
SPM caches the bundle — incremental builds won't pick up resource changes.

## Settings Window for MenuBarExtra Apps

MenuBarExtra accessory apps can't open Settings via cmd+, normally.
Two fixes:

1. Add a Settings button directly in the popover footer
2. Add an app menu programmatically:

```swift
private func setupAppMenu() {
    let menu = NSMenu()
    let appMenu = NSMenu()
    appMenu.addItem(NSMenuItem(title: "Settings...", action: #selector(openSettings), keyEquivalent: ","))
    appMenu.addItem(NSMenuItem.separator())
    appMenu.addItem(NSMenuItem(title: "Quit", action: #selector(quitApp), keyEquivalent: "q"))
    let appItem = NSMenuItem()
    appItem.submenu = appMenu
    menu.addItem(appItem)
    NSApp.mainMenu = menu
}
```
