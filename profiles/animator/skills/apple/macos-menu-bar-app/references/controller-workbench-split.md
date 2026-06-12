# Menu-bar controller + web workbench split

Use this when a hardware/native controller surface and a visual web workbench are being built together.

## Split the product into tracks

Do not force one app to own everything. Split responsibilities:

```text
menu-bar/controller app = local/native integration
web workbench           = visual/operator UI
native app shell        = optional richer Swift/SwiftUI container
widget/compact surface  = small always-on status surface
```

Menu-bar/controller owns:

- menu-bar status/popup;
- MIDI/CoreMIDI device discovery;
- hardware buttons/faders/LEDs;
- local window/session focus/select hooks;
- dictation/transcription hooks;
- selected target JSON / surface events;
- optional ACP client connectivity.

Web workbench owns:

- lane layout and multi-select;
- terminal streams and pinned highlights;
- bottom input/output composer;
- live full-page/motion views;
- routing, judge/eval queues, and run state;
- ACP adapter UI.

## Contract boundary

The tracks should communicate through schemas/files/events, not by editing each other's internals:

```text
run-state.schema.json
acp-targets.schema.json
handoff-packet.schema.json
surface-events.schema.json
sync-notes.md
```

The menu-bar app can emit surface events and selected-target state. The web app can expose run/lane state and consume controller events. Either can speak ACP if it is the right host, but neither should hard-code the other implementation.

## Hardware truthfulness

Do not fake hardware/audio semantics just to look good:

- LED state should come from real run/controller state or real analysed audio.
- AI voice meters should follow assistant/TTS output buffers, not room microphone jitter.
- Music EQ/VU mode can use musically weighted real bands for better visual response; that is weighting, not fake animation.

## Parallel-agent workflow

For large builds, use separate prompts/agents for menu-bar and web tracks, plus a sync note:

```text
## <timestamp> — <track>
Changed:
Needs from other track:
Assumptions:
Breaking changes:
```

If the project grows, add native-app and widget tracks rather than overloading the menu-bar app.
