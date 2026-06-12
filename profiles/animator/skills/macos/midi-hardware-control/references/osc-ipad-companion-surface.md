# OSC/iPad as a companion surface for MIDI hardware

Session learning from swarmy / swarm-deck: OSC is a useful optional layer when MIDI hardware is good for physical controls but weak for labelled dynamic feedback.

## Role split

```text
Pidge = durable handoff/event transport
ACP   = live agent/session control
MIDI  = physical hardware controls and LEDs
OSC   = rich soft UI control/display surface
```

Do not let OSC replace Pidge or ACP. Treat it as another surface adapter that reads/writes the same app-state/control-event contracts as MIDI.

## When OSC is worth adding

Add OSC when the user has an iPad/iPhone/OSC app and wants richer two-way display/control than MIDI can provide:

```text
mind-based slider indicators
task-based slider indicators
roundtable state panels
agent status labels
broadcast/hold modifiers
transport buttons
live meters / EQ / voice indicators
```

## Minimal address pattern

Start small. Use simple addresses that map to the app's existing lane/roundtable state.

```text
OSC in:
  /swarmy/mode <name>
  /swarmy/broadcast <text>
  /lane/<n>/effort <float>
  /roundtable/<name>/trigger <action>

OSC out:
  /lane/<n>/status <string>
  /lane/<n>/progress <float>
  /roundtable/<name>/state <string>
  /transport/play <0|1>
  /transport/pause <0|1>
  /transport/stop <0|1>
```

## Scope control

Do not jump to an iPhone/iPad native app before the core controller/workbench loop works. Recommended order:

```text
1. prove MIDI input + LED feedback
2. prove the workbench can show live lanes/state
3. prove the menu-bar/local bridge can route actions
4. add OSC as a high-resolution soft surface
5. consider native iPhone/iPad only after OSC/web proves the interaction model
```

## Practical design note

Use OSC for text/labels/sliders/meter state. Use MIDI for tactile controls and hardware LEDs. If a MIDI macro pad has hold/modifier buttons, mirror that modifier state to OSC so the iPad can show what the hardware is currently doing.
