# APC/SwarmDeck hardware controller patterns

Use this when turning a macOS menu-bar app into a hardware-backed control surface for agent/workbench runs.

## Product split

Keep the native controller app and the visual Workbench separate:

```text
menu-bar/controller app = local hardware, MIDI, dictation, focus/select, status popover
web Workbench           = lane UI, terminal streams, live view, routing/eval panels
contracts/Pidge/ACP     = shared state and transport/control boundaries
```

The menu-bar app should not own the full visual Workbench layout. The web Workbench should not own MIDI/CoreMIDI/AppleScript hardware code.

## APC MINI v0 behaviour

For the original APC MINI, the useful v0 is not rich RGB identity. Treat it as a functional control/attention surface:

- clip-stop/red buttons 1-8 select/focus sessions 1-8;
- Shift + clip-stop buttons select/focus sessions 9-16;
- live bridge should freeze the session map at startup so buttons do not reshuffle mid-run;
- restart the bridge to refresh mapping after windows/sessions change;
- selected target should be written to a JSON file that Alfred/Workbench can read.

## LED semantics

Do not overclaim colour support on the original APC MINI. The same velocity may not mean the same colour on every control region.

Working model until a full velocity sweep proves otherwise:

```text
grid pads          = green plus limited/region-dependent red/orange/blink states
clip/round row     = red-only or red-dominant
right-side buttons = green-only or green-dominant
shift LED          = input works; LED may be unavailable/not useful
```

Normal music audio will not light the controller by itself. LEDs change only when an app routes MIDI to the APC MINI output port. VDMX/SwarmDeck can animate it by sending note messages intentionally.

## EQ / audio-reactive rule

No fake frequency animation. If a display looks like an EQ/VU meter, it must be driven by real analysed audio.

Acceptable distinction:

```text
music EQ mode = real system/music audio analysis
AI voice mode = assistant/TTS output audio only, not room microphone
mic input     = optional diagnostic, not default voice meter
```

AI voice output is cleaner than microphone input: no room jitter, keyboard noise, or feedback. If latency exists, align the LED/render stream to the owned output buffer.

For the old APC MINI, EQ is likely a functional green/red/orange VU-style meter, not a lush RGB spectrum. An RGB controller is justified if profile colours, rich state language, or expressive animations become core.

## Dictation/control modes

Model at least these modes, even if some are stubs initially:

```text
focus selected agent/session
select target only for Alfred/Workbench
focus + dictate
interactive chat-back
multi-select send
APC surface display
music EQ/VU mode
AI voice-output-only meter mode
```

Dictation can start by triggering an existing app/Alfred workflow. If macOS dictation is too finicky, an owned Whisper/Hermes transcription path may be cleaner.

## Menu-bar app shape

A menu-bar app is the right product shape for persistent local control. It should provide:

- device status;
- current mode;
- selected target;
- target/session list;
- Focus / Select / Dictate / Chat actions;
- start/stop for live hardware bridge;
- settings for MIDI device, output JSON path, and ACP/Workbench endpoints.
