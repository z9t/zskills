# Swarmy freestyle dictation mode (APC MINI / iTerm / Voice Type)

Session-derived pattern for building a day-to-day, non-roundtable controller mode.

## Intent

Freestyle mode is not a multi-lane/roundtable acceptance test. It is a day-to-day launcher/control mode where a physical lane button selects an agent terminal, toggles Voice Type dictation, captures the dictated command, sends it, and renders early health/progress feedback.

## Controller gesture model

Use the original APC MINI `modeh` row (notes `64-71`, buttons above faders) as lane buttons 1-8.

Per-lane press cycle:

```text
1st press
  focus exact iTerm lane/session
  send Voice Type hotkey, usually alt+;
  lane button = flashing red
  meaning = dictation active / recording command

2nd press
  send Voice Type hotkey again to stop dictation
  capture terminal/session text before and after dictation
  write voice-output and diff files
  lane button = flashing yellow
  meaning = review dictated output for accuracy before send

3rd press
  send Return to submit command
  wait initCheckDelaySeconds
  capture model init output
  classify small vs hard problems
  lane button = green/yellow/red according to health
  populate lane grid with initial milestone/progress state
```

## LED state language

Original APC MINI velocity states:

```text
off              empty / idle
flashing red     dictation active
flashing yellow  dictated text waiting for review
solid green      command sent and model appears to be working
solid yellow     small/non-fatal problem; agent can proceed
solid red        hard problem; hold for configured duration
flashing red     unresolved hard problem, attention needed, or dependency-critical lane
```

Escalation rule:

```text
solid red for solidRedBeforeEscalateSeconds
then flashing red if not cleared
if dependent tasks require this lane, flash red immediately
```

## Voice output capture

Do not rely only on stdout NDJSON or model prose. Capture durable files per lane:

```text
runtime/freestyle/lane-N-before.txt
runtime/freestyle/lane-N-after-dictation.txt
runtime/freestyle/lane-N-voice-type-output.txt
runtime/freestyle/lane-N-diff.txt
runtime/freestyle/lane-N-after-send.txt
runtime/freestyle/lane-N-model-init-output.txt
runtime/freestyle/lane-N.json
runtime/freestyle/events.jsonl
```

The v0 practical extraction method is terminal/session text delta:

```text
before = iTerm session contents before starting Voice Type
after  = iTerm session contents after stopping Voice Type
delta  = suffix/common-prefix difference
```

This is not a true shell readline buffer diff, but it is usable for auditing Voice Type output vs the command actually sent.

## iTerm focusing

Use AppleScript window IDs, not volatile window indexes:

```text
list iTerm sessions -> window id + tab + session index
focus by window id, tab, session
```

Then send hotkeys/Return after focusing. Keep stable frozen lane maps for the bridge process; restart the bridge if iTerm session topology changes.

## Health classification

Use configurable regex lists rather than hard-coded assumptions:

```text
smallProblemRegex:
  open.?viking
  memory
  warning

hardProblemRegex:
  API call failed
  HTTP 401/403/429
  Insufficient balance
  Traceback
  Exception
  panic
  No such file
  permission denied
```

Small problems go solid yellow if the model can keep working. Hard problems go solid red, then flashing red after the configured timeout. Dependency-critical hard failures flash red immediately.

## Milestones

Do not force every task to have exactly eight milestones. Agents should emit a natural number of milestones for the task, then the hardware view rolls them up to the visible physical slots. In freestyle v0, show initial sent/working/problem states first; full milestone extraction can be added later through the same event-file channel.

## Config placement

Put freestyle timing and classifier settings in the shared deck config so the deck-bench guide/editor and hardware bridge agree:

```text
configs/swarm-deck.config.json
freestyle.voiceType.toggleHotkey = alt+;
freestyle.timing.initCheckDelaySeconds
freestyle.timing.solidRedBeforeEscalateSeconds
freestyle.problemClassifiers.smallProblemRegex
freestyle.problemClassifiers.hardProblemRegex
```

## Pitfalls

- Announce physical tests before running them: what device, where to watch, duration, expected cells.
- Keep human-facing cell references as `1-8` left-to-right; code can remain note offsets `0-7`.
- If a channel/value appears to be a colour but all pads flash, record that the channel may encode behaviour, not just brightness/colour.
- If Voice Type hotkey does nothing, check macOS Accessibility/Input Monitoring permissions for the process sending CGEvents.
- Do not claim milestone support is complete until the bridge actually consumes event files and renders task milestones.
