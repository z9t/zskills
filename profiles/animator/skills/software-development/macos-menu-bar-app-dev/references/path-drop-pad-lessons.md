# Path Drop Pad Lessons (May 2026)

Key macOS menu bar app insights from building Path Drop Pad.

## Right-Click Context Menu

- `MenuBarExtra` provides left-click popover only
- SwiftUI `contextMenu` on `MenuBarExtra` label is insufficient for reliable right-click behavior
- `NSStatusItem` (AppKit) is required for reliable right-click → "Open Studio" / "Quit"
- If right-click context menu is required, start with NSStatusItem, don't try to retrofit it

## Multi-Monitor Positioning

- Menu bar popovers/windows that follow the user between displays can be useful
- But they can also trap the user unable to reposition the window comfortably
- Three-screen setups (common for Mac development) are particularly delicate
- Test popover/window behavior changes on ALL connected displays, not just the primary

## Menu Bar Icon State Language

A simple emoji-derived icon language works well for menu bar utilities:

| Icon | State | Meaning |
|------|-------|---------|
| 📎 | Empty / base | App is running, no active content |
| 🖇 | Collected | Paths/files have been collected |
| 🗒 | Writing | Draft/jot mode active |

This is better than complex SVG icons at menu bar size.
