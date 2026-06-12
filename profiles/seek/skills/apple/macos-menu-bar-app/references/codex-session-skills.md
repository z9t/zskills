# Related Codex-Created macOS Skills (historical)

Two skills were created in a Codex session (Path Drop Pad, 2026-05-24).
The `~/Documents/Code/skillmd/` directory no longer exists — the skills themselves
are gone, but their patterns are absorbed into this skill and the auth-dish pipeline.

## macos-status-item-utility (absorbed into this skill)
Covered: MenuBarExtra vs NSStatusItem architecture, popover decisions,
shell validation for menu bar apps. All patterns are now in this skill's
main body and the "Menu Bar Icons — The Pattern That Works" section.

## macos-automation-handoff (absorbed — see auth-dish handoff reference)
Covered: Finder ingestion, browser ingestion, Notes export, clipboard splitting,
lane-specific diagnostics. The auth-dish Pidge handoff pattern at
`references/auth-dish-pidge-menu-bar-handoff.md` captures the handoff workflow.
For general Finder/browser integration, this is not an auth-dish-specific need.

## Where the implementation lives
- Round 1 starter: `~/Documents/Code/auth-dish-pipeline/AuthDishRound1Implementation.swift`
- Round 19 (complete): `~/Documents/Code/auth-dish-pipeline/implementation-round19-menubar.swift`
- Built app: `~/Documents/Code/auth-dish-pipeline/build/round19/AuthDishRound19.app/`
- All 32 rounds: `~/Documents/Code/auth-dish-pipeline/implementation-round*.swift`

## Active Codex References (on disk, found June 2026)
The Codex plugin cache contains current menu bar reference files:
- `~/.codex/.tmp/plugins/plugins/build-macos-apps/skills/swiftui-patterns/references/menu-bar-extra.md`
  — MenuBarExtra, activation policies, Dock behavior, label length limits (≤30 chars)
- `~/.codex/.tmp/plugins/plugins/build-ios-apps/skills/swiftui-ui-patterns/references/menu-bar.md`
  — Command menus, keyboard shortcuts, focused state, Settings integration

## Menu Bar Starter Shell (active, on disk)
Reusable macOS menu bar applet shell — copy this to start a new app:
`~/Documents/Code/utilities/starter-shells/macos-menu-bar/`
- `MenuBarAppletKit/` — AppletModels, AppletMenuView, AppletStore, AppletAuditLog, AppletSetupWindow
- `DateFormatting.swift` — reusable formatting
- `README.md` — adaptation checklist
- `DO_AND_DONT.md` — icon dos/don'ts from real failures (emoji: ✅, complex SVGs: ❌)

## SVG Rasterizer (active, on disk)
For converting SVGs to PNGs (app icons, logos, asset pipelines):
`~/Documents/Code/utilities/scripts/svg-rasterize/svg-rasterize.py`
Handles `currentColor` normalization, transparent-white, batch/single-file modes.
Used by auth-dish for provider logo asset generation.
