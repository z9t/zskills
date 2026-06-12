# Dictation Menu Bar App — Worked Example

A complete macOS menu bar dictation app built from the starter shell pattern.
All files at `~/code/dictation/` on the target machine.

## Project Structure

```
dictation/
├── 01-voice-type-findings-full-report.md    # Reverse engineering of a reference app
├── 02-recommendations.md                     # MVP scope, architecture, sequencing
├── 03-practical-tips-and-data-guide.md       # Swift models, permissions, diagnostics
├── 04-expert-starter-guide-addendum.md       # Round-1 product definition, service seams
├── 05-reverse-engineering-guide.md           # Ghidra/runtime trace methodology
├── 06-menu-bar-states-and-indicators.md      # Full state machine + popover layouts
├── starter-shell/                            # Reusable MenuBarAppletKit
│   ├── MenuBarAppletKit/
│   │   ├── AppletModels.swift                # Status snapshot, items, states
│   │   ├── AppletMenuView.swift              # Menu bar popover layout
│   │   ├── AppletStore.swift                 # Local JSON config persistence
│   │   ├── AppletAuditLog.swift              # JSONL audit trail
│   │   └── AppletSetupWindow.swift           # Setup window header utility
│   ├── DateFormatting.swift
│   ├── DO_AND_DONT.md                        # Icon rendering dos/don'ts
│   └── README.md                             # Adaptation checklist
├── icons/                                    # Pre-rendered emoji menu bar icons
│   ├── mic-classic.png / @2x                # 🎤 Default identity
│   ├── mic-studio.png / @2x                 # 🎙️ Broadcast look
│   ├── speaking-head.png / @2x              # 🗣️ Dictation act
│   ├── speech-bubble.png / @2x              # 💬 Text output
│   ├── headphones.png / @2x                 # 🎧 Audio/monitoring
│   ├── state-recording.png / @2x            # 🔴 Active recording
│   ├── state-record-btn.png / @2x           # ⏺️ Ready to record
│   ├── state-stop.png / @2x                 # ⏹️ Recording ended
│   ├── state-done.png / @2x                 # ✅ Transcription complete
│   ├── state-warning.png / @2x              # ⚠️ Permission/error
│   ├── state-locked.png / @2x               # 🔒 Privacy mode
│   └── render-icons.swift                    # Re-run to add more emoji
├── svg-rasterize/                            # SVG-to-PNG utility
├── codex-references/                         # Codex menu bar pattern docs
├── emoji-menubar-icon-skill/                 # Full emoji icon skill + references
└── menu-bar-mirror-skill/                    # Popover PNG capture
```

## Product Definition

One line: **press hotkey → speak → stop → local transcript appears → paste/copy works → user knows what happened.**

Everything else (Whisper, rewrite, cloud) waits for Round 2.

## Key Design Decisions

1. **MenuBarExtra** (not NSStatusItem) — simpler, no right-click requirement yet
2. **Apple Speech first** — local, no API key, works offline
3. **AVAudioEngine** for capture — not AVAudioRecorder (more control)
4. **Pasteboard insertion** that restores previous clipboard — do not abuse the user's clipboard
5. **Emoji menu bar icons** — no SVG complexity, `isTemplate = true` handles light/dark
6. **Explicit observable states** — user always knows if recording, transcribing, or idle
7. **No transcript logging by default** — privacy posture from day one

## State Machine

```
IDLE ──hotkey──▶ READY ──mic acquired──▶ RECORDING ──stop/silence──▶ TRANSCRIBING
  ▲                                                                        │
  │                                                                        ▼
  └─────────────── DONE ◀── INSERTING ◀────────────────────────────────────┘
                       (1.5s flash)
```

9 states total (see `06-menu-bar-states-and-indicators.md` for full popover layouts).

## Relevant Skills

- `emoji-menubar-icon` — icon rendering, `render-icons.swift` script
- `menu-bar-mirror` — popover PNG capture for visual QA
- `macos-menu-bar-app` — this skill, build/deploy/icon patterns
- `macos-app-reverse-engineering` — Ghidra/runtime trace methodology (perfeng profile)
