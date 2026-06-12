# Direct MIDI capture before over-engineering

Use this when a controller is physically available and the user can press controls faster than the agent can reverse-engineer vendor preset files.

## Trigger

The user says or implies manual discovery is easy, e.g.:

```text
I could have pressed every button by now.
```

Treat that as a workflow correction. Stop over-optimising binary/preset reverse engineering and switch to a capture pass.

## Pattern

1. Start a short CoreMIDI input capture.
2. Ask the user to press/turn controls in a simple order.
3. Save raw JSONL with timestamps, source endpoint, status kind, channel, note/CC/value/velocity, and bytes.
4. Parse into a summary by source/kind/note/CC and an ordered event list.
5. Parse into a summary by source/kind/note/CC and an ordered event list.
6. If the user reports the press order was weird/snaking, do not automatically ask for a redo. First extract durable facts: endpoints, event kinds, likely note/CC ranges, side-button candidates, and whether knobs are CC vs pitch-bend. Request a second pass only for physical labels/order that actually matter.
7. Only request a second pass if physical position labels are ambiguous and needed for the current design step.

Short labelled passes beat one large unlabelled pass:

```text
Pass 1: pads only, 30s, strict rows left-to-right/top-to-bottom.
Pass 2: knobs only, 30s, one bank at a time, left-to-right.
Pass 3: side/transport buttons only, 15s.
```

## Endpoint lesson from SINCO SMC-PAD

A controller can expose multiple CoreMIDI endpoints with different semantics. In the SMC-PAD case:

```text
SINCO SMC-PAD-Private
SINCO SMC-PAD-Master
SINCO Port 3
```

Observed behaviour:

```text
Port 3 carried most factory pad/button/knob events.
Private/Master carried the specifically configured PAD1 note event.
Knobs emitted Pitch Bend streams, not CC, until reconfigured.
Pads/buttons emitted Note On/Off.
```

Do not assume one endpoint is the whole device. Capture all matching sources if unsure.

## Capture output format

Use JSONL so future agents can parse without replaying hardware:

```json
{"timestamp":"2026-05-28T02:11:32Z","elapsed":27.615,"source":"SINCO Port 3","kind":"noteOn","channel":1,"note":4,"velocity":127,"bytes":[144,4,127]}
{"timestamp":"2026-05-28T02:11:37Z","elapsed":37.086,"source":"SINCO Port 3","kind":"pitchBend","channel":7,"bytes":[230,0,1]}
```

Summaries should include:

```text
event counts by source and kind
unique notes / CCs / pitch-bend channels
ordered non-SysEx events
likely side/other buttons by timing or labelled pass
```

## Pitfall

Vendor preset reverse engineering is still useful for generated presets, but it is not the fastest way to build a v0 action map when the device is connected and the user can press controls.
