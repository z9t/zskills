---
name: project-starters
description: Use when starting a new project of a known type (macOS menu bar app, Swift app, iOS app) or when asked to create a starter shell / project scaffold. Covers the starter-shells system in ~/Documents/Code/utilities/starter-shells/.
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [project, starter, scaffold, boilerplate, menu-bar, swift, macos]
    related_skills: [emoji-menubar-icon, writing-plans]
---

# Project Starters

Pre-built project scaffolds for common project types. Copy a shell, rename
the project-specific parts, and start building immediately.

## Where They Live

```
~/Documents/Code/utilities/starter-shells/
├── README.md              # how to use + how to create new shells
├── macos-menu-bar/        # SwiftUI MenuBarExtra + setup window
│   ├── README.md          # checklist to adapt
│   ├── DO_AND_DONT.md     # lessons from real builds
│   ├── MenuBarAppletKit/  # generic reusable shell
│   ├── DateFormatting.swift
│   └── Package.swift.starter
├── macos-swift-app/       # (planned)
└── ios-app/               # (planned)
```

## When to Use

- Starting a new macOS menu bar app
- User says "scaffold a new project" or "create a starter shell"
- Porting the same app pattern to a new project
- Learning from a previous build's mistakes (the DO_AND_DONT.md)

## Using a Starter Shell

```bash
cp -r ~/Documents/Code/utilities/starter-shells/macos-menu-bar ~/Code/my-new-app
cd ~/Code/my-new-app
# Follow the shell's README.md checklist — rename everything, adapt config
swift build
```

The MenuBarAppletKit files are generic — use them as-is. The project-specific
adapter layer (AppModel, Adapter, Config, SetupView) needs to be written fresh
for each project.

## Creating a New Starter Shell

1. Build a real project first (don't pre-design the shell in a vacuum)
2. After it works, extract the reusable parts
3. The reusable core must work without the original project
4. Include: README with checklist + DO_AND_DONT with failure log
5. Copy from the original — do NOT symlink or delete the original
6. The original project keeps its adapter layer

## Menu Bar Icon

Use the `emoji-menubar-icon` skill for menu bar icons. The DO_AND_DONT.md
in the starter shell documents every approach that failed in the DNSdish build.

## Pitfalls

1. **Designing the shell before the real project.** Build first, extract after.
   Pre-designed shells that haven't been battle-tested are usually wrong.

2. **Symlinking instead of copying.** SOOPBar consumed the original shell by
   taking it. Future projects broke because the shell was gone. Always COPY,
   never move or symlink the shell directory.

3. **Bundling project-specific logic into the reusable shell.** The shell must
   work without the project existing. If it contains project names, URLs, or
   business logic, it's not a shell — it's a fork.

4. **Skipping the DO_AND_DONT document.** The failure log is the most valuable
   part. Future agents will repeat your mistakes if you don't write them down.

## What Did Not Work

- Starting SOOPBar from DNSDish directly (took the shell, left nothing)
- SVGs at menu bar size (97-path Pixelmator exports — see emoji-menubar-icon)
- Programmatic NSBezierPath icon drawing at 18px
