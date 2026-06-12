# Menu Bar Applet Starter Shell

The reusable macOS menu bar applet shell lives at:
`~/Documents/Code/utilities/starter-shells/macos-menu-bar/`

It provides:
- `MenuBarAppletKit/` — generic applet models, views, store, audit log
- `DateFormatting.swift` — reusable date formatting
- `README.md` — checklist for adapting to a new project
- `DO_AND_DONT.md` — menu bar icon dos/don'ts based on real failures

The shell was extracted from DNSDish (May 2026). It separates generic menu bar
UI from project-specific logic. See the README in the shell directory for the
full adaptation checklist.

The emoji-based icon approach (this skill) is the recommended icon strategy
for new menu bar apps built from this shell.
