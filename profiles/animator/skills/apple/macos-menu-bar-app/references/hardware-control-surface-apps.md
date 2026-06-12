# Hardware-backed menu bar control apps

Use this for menu bar apps that bridge physical controllers (MIDI/HID/etc.) to local agent/window/workbench state.

## Product shape

For a persistent hardware control surface, use a macOS menu-bar app rather than a permanent terminal script. Keep scripts as fast probes/test harnesses, then move proven internals into services.

Typical services:

```text
CoreMIDIService / DeviceService
  discover devices
  read buttons/faders
  send LED feedback

TargetService
  list/focus/send to local targets: iTerm, Codex, Hermes, Claude, browser tabs

SelectionStore
  write/read selected target JSON for Alfred or other external tools

DictationService
  v0: trigger existing dictation/Alfred command
  later: owned Whisper/local/Hermes transcription

SurfaceRenderer
  canonical app/task/window state -> hardware LEDs

ModeController
  focus, select, dictate, chat-back, task-board, audio/EQ, etc.
```

## SwarmDeck lessons

Max explicitly preferred SwarmDeck to become a menu bar app once APC MINI/iTerm control became useful.

Immediate pattern:

```text
clip-stop/red buttons 1-8         -> iTerm sessions 1-8
Shift + clip-stop/red buttons 1-8 -> iTerm sessions 9-16
```

Mode split:

```text
focus   bring selected target forward
select  write selected target JSON only; Alfred composes/sends later
dictate focus target then trigger dictation/transcription
chat    bring target forward for an interactive conversation
```

For target selection, freeze the target map at bridge startup so physical buttons remain stable while the user is working. Restart the app/bridge to refresh after opening/closing/rearranging windows.

Use a JSON selection file as the handoff contract to Alfred/workflows:

```json
{
  "index": 9,
  "name": "term",
  "window": 5,
  "tab": 1,
  "session": 2,
  "selectedAt": "2026-05-27T20:03:19Z",
  "source": "apc-mini-clip-stop"
}
```

## Dictation

Do not block hardware control on macOS dictation being reliable. Provide an external hook first, but design for an owned path:

```text
controller button/chord -> record audio -> Whisper/local model/Hermes transcription -> paste/send transcript to selected target
```

For voice visualisation, avoid room-mic jitter by driving meters from the AI/TTS output buffer/stream when possible.

## Implementation notes

- Use AppKit `NSStatusItem` if right-click menu or precise control is needed.
- Add a compact popover/debug view: device status, current mode/bank, target map, selected target, dictation state, logs.
- Keep low-level hardware probes/scripts in the repo for debugging even after the menu-bar app exists.
- If using iTerm AppleScript helpers, `ASCII character 9` is safer for tab-delimited output than the token `tab`, which may be emitted literally in some contexts.
- When running Swift scripts via `swift script.swift`, `CommandLine.arguments[0]` may not locate sibling helper files; use `#filePath` or explicit paths.
