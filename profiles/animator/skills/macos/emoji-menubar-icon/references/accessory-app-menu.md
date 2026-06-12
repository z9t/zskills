# macOS Accessory App Menu Setup

Menu bar apps with `NSApp.setActivationPolicy(.accessory)` don't get a default
app menu. The Settings scene declared in SwiftUI won't be reachable via cmd+,
unless you create the menu manually.

## Pattern

```swift
func applicationDidFinishLaunching(_ notification: Notification) {
    NSApp.setActivationPolicy(.accessory)
    setupAppMenu()
}

private func setupAppMenu() {
    let menu = NSMenu()
    let appMenu = NSMenu()
    appMenu.addItem(NSMenuItem(
        title: "Settings...",
        action: #selector(openSettings),
        keyEquivalent: ","
    ))
    appMenu.addItem(NSMenuItem.separator())
    appMenu.addItem(NSMenuItem(
        title: "Quit MyApp",
        action: #selector(quitApp),
        keyEquivalent: "q"
    ))
    let appItem = NSMenuItem()
    appItem.submenu = appMenu
    menu.addItem(appItem)
    NSApp.mainMenu = menu
}

@objc private func openSettings() {
    NSApp.setActivationPolicy(.regular)
    NSApp.sendAction(Selector(("showSettingsWindow:")), to: nil, from: nil)
    NSApp.activate(ignoringOtherApps: true)
}

@objc private func quitApp() {
    NSApp.terminate(nil)
}
```

## Key Points

- `setActivationPolicy(.regular)` before opening Settings — accessory apps can't
  bring windows to front otherwise
- `NSApp.activate(ignoringOtherApps: true)` ensures the Settings window appears
- The app menu appears in the top-left when the menu bar popover is open
- `keyEquivalent: ","` maps to cmd+, (standard Settings shortcut)
- `keyEquivalent: "q"` maps to cmd+q (standard Quit shortcut)
