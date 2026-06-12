---
name: menu-bar-mirror
description: Capture macOS menu bar app popover as a PNG for visual review and design refinement. Use when building or refining menu bar app UIs — lets designers and builders see the exact dropdown appearance without needing to interact with the live app. Pattern from SOOPBar and DNSDish.
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [macos, menubar, swift, design, qa, screenshot, mirror]
    related_skills: [emoji-menubar-icon]
---

# Menu Bar Mirror — Popover PNG Capture

Render a menu bar app's popover content as a static PNG window so designers
and builders can review the exact UI without running the live menu bar app.
A single command produces a screenshot suitable for visual QA, handoff, or
comparison.

## When to Use

- Refining the look of a menu bar popover (fonts, spacing, colors, layout)
- Before claiming "dropdown UI is done" — verify visually with a mirror
- Handing off to a designer for review
- Comparing before/after states of a UI change
- Any time you'd otherwise write "looks good" without seeing it
- Integrating menu-bar screenshots into a broader visual evidence system such as a-eyes / Agent Eyes

Related reference: `references/agent-eyes-physical-capture.md` covers the boundary between menu-bar mirror capture, a-eyes evidence manifests, DNSDish local URL export, and iPad/Pushcut physical camera capture.

## Quick Start

```bash
cd ~/Code/my-menu-bar-app
./script/build_and_run.sh mirror
# → dist/MyApp-menu-mirror.png
```

## How It Works

The app binary is launched directly (not via `open`) with three environment
variables that trigger a debug rendering path in the AppDelegate:

```
APP_DEBUG_MENU_WINDOW=1        # opens a regular window instead of menu bar
APP_DEBUG_MENU_SNAPSHOT=<path> # where to save the PNG
APP_DEBUG_MENU_SNAPSHOT_DELAY=3 # seconds to wait before capture
```

The AppDelegate:
1. Sets activation policy to `.regular` (so a window appears)
2. Creates an NSHostingView with the same menu content view
3. Opens it as a regular NSWindow
4. Waits the specified delay
5. Renders the window contents to a PNG
6. Saves to the snapshot path
7. Terminates

## Build Script Fragment

Add to `script/build_and_run.sh`:

```bash
MIRROR_SNAPSHOT="$DIST_DIR/${APP_NAME}-menu-mirror.png"
MIRROR_DELAY="${2:-3}"

mirror)
    mkdir -p "$(dirname "$MIRROR_SNAPSHOT")"
    APP_DEBUG_MENU_WINDOW=1 \
      APP_DEBUG_MENU_SNAPSHOT="$MIRROR_SNAPSHOT" \
      APP_DEBUG_MENU_SNAPSHOT_DELAY="$MIRROR_DELAY" \
      "$APP_BINARY"
    test -s "$MIRROR_SNAPSHOT"
    printf '%s\n' "$MIRROR_SNAPSHOT"
    ;;
```

## AppDelegate Fragment

```swift
func applicationDidFinishLaunching(_ notification: Notification) {
    NSApp.setActivationPolicy(.accessory)
    openDebugMenuWindowIfRequested()
}

private func openDebugMenuWindowIfRequested() {
    guard ProcessInfo.processInfo.environment["APP_DEBUG_MENU_WINDOW"] == "1" else {
        return
    }

    NSApp.setActivationPolicy(.regular)

    let model = MyAppModel()
    let hostingView = NSHostingView(
        rootView: MyMenuContentView(model: model)
            .frame(width: 360)
    )
    let window = NSWindow(
        contentRect: NSRect(x: 120, y: 120, width: 390, height: 720),
        styleMask: [.titled, .closable, .resizable],
        backing: .buffered,
        defer: false
    )
    window.title = "\(APP_NAME) Menu Debug"
    window.contentView = hostingView
    window.makeKeyAndOrderFront(nil)
    NSApp.activate(ignoringOtherApps: true)
    model.refreshStatus()

    guard let snapshotPath = ProcessInfo.processInfo
        .environment["APP_DEBUG_MENU_SNAPSHOT"]
    else { return }

    let delaySeconds = ProcessInfo.processInfo
        .environment["APP_DEBUG_MENU_SNAPSHOT_DELAY"]
        .flatMap(Double.init) ?? 3

    Task { @MainActor in
        try? await Task.sleep(
            nanoseconds: UInt64(max(delaySeconds, 0) * 1_000_000_000)
        )
        saveDebugSnapshot(window: window, path: snapshotPath)
        NSApp.terminate(nil)
    }
}

private func saveDebugSnapshot(window: NSWindow, path: String) {
    guard let contentView = window.contentView else { return }
    contentView.layoutSubtreeIfNeeded()
    let bounds = contentView.bounds
    guard bounds.width > 0, bounds.height > 0,
          let representation = contentView
              .bitmapImageRepForCachingDisplay(in: bounds)
    else { return }
    contentView.cacheDisplay(in: bounds, to: representation)
    guard let data = representation.representation(
        using: .png, properties: [:]
    ) else { return }
    try? data.write(to: URL(fileURLWithPath: path))
}
```

## Important Details

- The env var name should be prefixed with the app name to avoid collisions:
  `DNSDISH_DEBUG_MENU_WINDOW`, `SOOPBAR_DEBUG_MENU_WINDOW`
- The mirror window reuses the **same menu content view** as the real popover —
  no separate view, no drift
- The delay is needed because SwiftUI renders asynchronously; 3 seconds is a
  safe default for complex views with network calls
- The app terminates after saving the snapshot — this is intentional, not a crash
- Run `./script/build_and_run.sh mirror` as a standalone command, not while the
  real menu bar app is running (the kill at the top handles this)

## Pitfalls

1. **Wrong env var name.** If the AppDelegate checks for `APP_DEBUG_MENU_WINDOW`
   but the script sets `MYAPP_DEBUG_MENU_WINDOW`, nothing happens. Match them.
2. **Delay too short.** Network calls or image loading in the menu view need time.
   If the PNG is blank, bump the delay.
3. **Mirror uses same model.** Any side effects from model init (starting services,
   writing files) will run during the mirror. Keep model init side-effect-free
   or guard with `isDebugMenuWindowRequested`.
4. **Window too small.** The content view frame in the debug window should match
   the popover width. If content is clipped, widen the debug window.
5. **Not a replacement for running the app.** The mirror shows layout, not
   interaction behavior. Follow up with live testing.
