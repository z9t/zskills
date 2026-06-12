# Hardware controller + menu-bar + web workbench split

Use this pattern when a project has a physical control surface, a macOS menu-bar utility, and a larger web/operator UI.

## Names and responsibilities

Do not make one app own everything. Split by runtime responsibility:

```text
web workbench
  owns lane/run UI, terminal streams, live views, bottom input/output, ACP routing panels, eval/judge views

hardware deck / controller surface
  owns physical control model, MIDI/HID mappings, LED semantics, button/fader modes, surface events

menu-bar app
  owns local macOS runtime, device discovery, MIDI service hosting, target selection, dictation/transcription hooks, native status popover
```

The menu-bar app can host/control the hardware service, but the web UI should consume shared state/contracts rather than directly embedding MIDI or AppleScript.

## Contract boundary

Use shared contracts/files/events between runtimes:

```text
run-state.schema.json
acp-targets.schema.json
handoff-packet.schema.json
surface-events.schema.json
sync-notes.md
```

The web workbench emits/consumes run state and ACP target state. The menu-bar app emits controller events and selected-target state. The hardware layer maps physical controls to semantic surface events.

## Useful v0 order

1. Keep the existing script/probe as a test harness.
2. Build menu-bar scaffold that can run/list/control the harness.
3. Write selected-target JSON and surface events.
4. Keep web UI working with sample state and contract files.
5. Add live ACP/Pidge integration behind adapters.

## Dictation / voice note

For controller-triggered dictation, do not depend permanently on macOS dictation if it is finicky. Treat it as one backend. A later owned path can be:

```text
button/chord -> record audio -> Whisper/Hermes transcription -> paste/send to selected target
```

Voice meters should analyse the AI/TTS output stream, not the room microphone, unless explicitly in diagnostic mode.

## Pitfalls

- Do not let the web app own CoreMIDI/AppleScript directly.
- Do not let the menu-bar app own the full lane/workbench layout.
- Do not block v0 on a future iPhone/iPad/widget/native-shell expansion.
- Keep physical-controller LEDs tied to real state/audio, not fake status animations unless explicitly marked as demo/sample mode.
