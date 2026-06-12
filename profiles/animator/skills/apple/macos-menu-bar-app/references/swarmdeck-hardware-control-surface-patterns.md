# Hardware control surface menu-bar patterns

Session-derived patterns from SwarmDeck / APC MINI work. Use as durable guidance for macOS menu-bar apps that drive physical controllers and coordinate with a separate web workbench.

## Split native hardware control from visual workbench

Use two parallel tracks when the project has both a hardware controller and a rich web/operator UI:

```text
Track A: macOS menu-bar/controller app
Track B: web Workbench UI
Shared: JSON schemas/contracts + sync notes
```

The menu-bar app owns native/device concerns:

- CoreMIDI device discovery and button/fader input;
- MIDI LED output/rendering;
- iTerm/Hermes/Codex focus/select glue where needed;
- selected-target JSON/event files;
- dictation/transcription hooks;
- compact controller status popover.

The web app owns rich layout/interaction:

- lane/run/roundtable UI;
- bottom input/output composer;
- ACP routing/handoff/judge panels;
- terminal streams and pinned highlights;
- live page display and eval/review modes.

Communicate through contracts, not by editing each other's internals.

## Useful contract files

For a controller + workbench split, seed these early:

```text
contracts/run-state.schema.json
contracts/acp-targets.schema.json
contracts/handoff-packet.schema.json
contracts/surface-events.schema.json
contracts/sync-notes.md
```

Sync note format:

```text
## <timestamp> — <track>
Changed:
Needs from other track:
Assumptions:
Breaking changes:
```

## APC MINI original LED model cautions

Do not assume full RGB semantics on first-generation APC MINI. Treat LED support as controller-specific and verify with a velocity sweep.

Observed useful model for original APC MINI:

- grid pads light, mostly green with some red/orange/blink states depending on note/velocity;
- bottom clip-stop / round row appears red-only or red-dominant;
- right-side scene buttons appear green-only or green-dominant;
- Shift note input can work even if the Shift LED is not useful;
- velocity values outside the known set may alias or do nothing — test before designing colour language.

Known useful velocities from the session:

```text
0   off
1-6 observed colour/blink states
127 VDMX-style static on; grid green, clip-stop red
```

For future controllers, run a representative full velocity sweep before writing UI semantics.

## MIDI output and music caveat

Controller LEDs are lit by MIDI messages sent to the controller output port; normal audio/music playback does not light the controller. DAWs/VDMX/Workbench can light it if they intentionally route MIDI notes to the APC output.

Typical note message pattern:

```text
channel 1
note_on note=N velocity=V
note_off note=N velocity=127
```

No SysEx/init was needed in the observed original APC MINI path once the channel/note map was correct.

## Dictation / voice mode preference

For agent-control hardware, prefer clean AI-output or explicit dictation buffers over live room microphone meters. Room mic visualisers become jittery/noisy. If building a voice meter, analyse the assistant/TTS audio being played or a controlled transcription stream, not ambient room audio.
