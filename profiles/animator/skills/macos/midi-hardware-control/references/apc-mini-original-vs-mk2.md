# APC mini original vs APC mini mk2: macOS/CoreMIDI + VDMX notes

Use this when working with Max's original Akai APC MINI as a physical control surface. This note captures a verified debugging path for MIDI input and LED feedback on macOS.

## Device identity

Max's unit is the original APC MINI, not mk2.

Verified local CoreMIDI naming:

```text
SOURCE[0] display=APC MINI
DEST[0] display=APC MINI
USB/MIDIServer owner: APC MINI
```

Do not use APC mini mk2 RGB protocol for this controller unless the hardware name/model changes.

## Original APC MINI map verified from VDMX templates

Local VDMX template files:

```text
/Users/max/Library/Application Support/VDMX/VDMX6 templates/APC Mini Basic
/Users/max/Library/Application Support/VDMX/VDMX6 templates/APC Mini Quad
```

These are XML plists containing embedded binary plists (`layerSnapData`, `pluginSnapData`). Use Python `plistlib` to extract/decode them.

VDMX mappings decoded from `pluginSnapData`:

```text
/MIDI/ch. 1/note [0-63]      grid pads
/MIDI/ch. 1/note [64-71]     bottom clip-stop row above faders
/MIDI/ch. 1/note [82-89]     right-hand scene/function buttons
/MIDI/ch. 1/note [98]        shift
/MIDI/ch. 1/ctrl [48-55]     faders 1-8
/MIDI/ch. 1/ctrl [56]        master fader
```

Grid numbering on original APC MINI:

```text
bottom row: 0-7
next row:   8-15
...
top row:    56-63
```

## BTT command-byte pitfall

BetterTouchTool's MIDI viewer may show decimal command bytes. Decode them, but do not over-trust them for output channel selection:

```text
159 = 0x9F = Note On channel 16
143 = 0x8F = Note Off channel 16
191 = 0xBF = Control Change channel 16
```

In this session, BTT output looked channel-16-ish, but CoreMIDI/VDMX live evidence showed the useful mapping is channel 1:

```text
IN 90 38 7F -> note on, ch 1, note 56
IN 80 38 7F -> note off, ch 1, note 56
```

Workflow rule: use BTT as evidence of presence/input values, then confirm with a direct CoreMIDI input monitor before changing LED output protocol.

## VDMX feedback sender values

Decoded VDMX `stateSender` / `dataSender` values for APC Mini feedback:

```json
{
  "noteRangeLow": 0,
  "noteRangeHigh": 127,
  "channel": 0,
  "outputLabel2": "APC MINI-APC MINI",
  "staticVelFlag": true,
  "staticVel": 127,
  "noteRangeSendNoteoffs": true
}
```

`channel: 0` in the VDMX archive means MIDI channel 1.

Decoded VDMX clip-state templates:

```text
clipState 0 -> number 0
clipState 1 -> number 1
clipState 2 -> number 2
clipState 3 -> number 5
clipState 4 -> number 5
```

A raw LED test that finally lit the controller used:

```text
Note Off ch.1 notes 0-127 velocity 127
Note On  ch.1 notes 0-63 velocity 127
Note On  ch.1 notes 64-71 velocity 127
Note On  ch.1 notes 82-89 velocity 127
Note On  ch.1 note 98 velocity 127
```

Observed result: grid lit green; row above faders lit red. Velocity 127 is accepted and acts like VDMX's static-on state.

Later physical colour sweep observations on Max's original APC MINI:

```text
Velocity 0   off
Velocity 1   grid green; clip-stop/record row red solid; RHS mostly green-ish
Velocity 2   grid green flashing on edge pads / mixed middle; clip-stop row red flashing; one RHS modifier flashes green/off
Velocity 3   grid edge pads red solid, middle green; clip-stop row red solid
Velocity 4   grid edge pads red flashing, middle green; clip-stop row red solid
Velocity 5   grid edge pads orange solid, middle green; clip-stop row red solid
Velocity 6   grid edge pads orange flashing, middle green; clip-stop row red solid
Velocity 127 VDMX-compatible solid on: grid green solid; clip-stop row red solid
```

Practical semantic palette for an agent workbench:

```text
0   off / empty
127 solid on / done / VDMX-compatible state
2   active/attention blink where supported
4   blocked/error blink where supported
5   queued/warning amber-ish
6   queued/warning blinking amber-ish
```

The original APC MINI is not clean full RGB like mk2. The same velocity renders differently across grid, clip-stop row, and RHS scene/function buttons. Treat colour as semantic best-effort, not precise RGB.

## Python extraction recipe for VDMX templates

```python
from pathlib import Path
import plistlib

src = Path('/Users/max/Library/Application Support/VDMX/VDMX6 templates/APC Mini Basic')
root = plistlib.load(open(src, 'rb'))
plugin = plistlib.loads(root['pluginSnapData'])
objects = plugin['$objects']

# Then resolve plistlib.UID references from NSKeyedArchiver objects.
# Look for strings/keys: dataSender, stateSender, staticVel, clipState,
# singleNote, senderType, /MIDI/ch. 1/note [...], APC MINI-APC MINI.
```

Useful decoded object shapes:

```json
{"dataSender": {"noteRangeLow": 0, "channel": 0, "staticVel": 127, "noteRangeHigh": 127}, "templates": [...]}
{"wantsEnbl": true, "ltch": false, "tog": false, "src": "/MIDI/ch. 1/note [56]", "echNm2": "APC MINI-APC MINI"}
```

## CoreMIDI send/receive lessons

Use Swift/CoreMIDI for zero-install probes before installing `mido`/`python-rtmidi`.

Important send pattern: allocate enough `MIDIPacketList` capacity, initialise, add, then `MIDISend`. Check status codes. A too-quick/unsafe packet allocation can silently look like a protocol problem.

Robust event strategy:

1. Enumerate CoreMIDI source/destination by display name.
2. Open input and output in the same test.
3. Press a real pad; log incoming raw bytes.
4. Echo feedback to the same note on ch.1 with velocity 127.
5. Only after echo/output works, map app state to LEDs.

## Agent workbench surface model from this session

Max's desired abstraction is a generic physical agent-status/timeline surface, not an Ableton clone and not only an a-eyes run controller.

Core model:

```text
APC MINI = physical agent mixer
lane/column = one agent/window/workstream/task owner
fader = effort/autonomy/budget
clip-stop button above fader = select/focus lane
Shift + lane button = zoom into that agent
8x8 grid = task/timeline cells
RHS scene/function buttons = bank/page/global actions
Shift = modifier/page/state indicator
```

Default overview mode:

- show up to 8 agents/workstreams/windows;
- each lane has up to 8 visible task/progress slots;
- queued/planned tasks show orange-ish;
- active/tool-calling task flashes/pulses;
- done cells go green;
- blocker/failure cells go red;
- if the agent needs Max/input/question, the lane/cell flashes red or orange.

If an agent has more than 8 tasks, prefer condensation into 8 meaningful groups/phases; otherwise show a sliding window around the current active task. Most runs should fit <=8 meaningful task groups.

Zoom mode:

- Shift + lane button enters `surface.zoom_agent` / selected-agent detail;
- the grid becomes a left-to-right detailed task/subtask timeline;
- coarse overview cells can expand into subtasks;
- Shift + scene/function can switch bank/page;
- Shift + pad can open/acknowledge/retry the task represented by that cell.

Potential banks:

```text
1. agents 1-8
2. agents 9-16 or workstreams 1-8
3. roundtable/eval seats
4. budget/token/effort view
5. questions/attention queue
6. voice/conversation mode
7. daily task map / Kanban resource board
```

Daily task/resource mode:

- the surface can be an ambient task board for Max's day, not only a bot remote control;
- Soop/coordinator maps daily tasks/projects/workstreams onto lanes in the morning;
- grid cells show subtasks/checklist/timeline state: orange queued/planned, green done, flashing active, red blocked/late, flashing red/orange needs Max;
- fader becomes priority/resource weight: low = background, middle = normal, high = allocate more agents/tooling/retries, top = urgent/swarm this lane;
- coordinator must translate fader priority into concrete actions (assign another agent, increase budget, interrupt lower-priority work, run checks, or ask Max). Do not imply the fader magically makes work faster.

Audio/EQ modes must be real, not decorative:

- do not ship fake/random frequency bars; if LEDs look like an EQ, they must be driven by captured audio and real FFT/filter-bank analysis;
- if real audio capture/FFT is unavailable, disable the mode or report the missing capture path rather than faking data;
- split `music/system-audio visualizer` from `voice conversation meter` — music mode should minimise latency, while voice/TTS mode may be intentionally delayed/aligned because the app owns the capture/playback path;
- first prove real capture, real 8-band energy, source muting drops bands, bass-heavy vs treble-heavy audio changes different bands, APC LEDs render the analysed bands, and latency is measured.

Suggested default music bands should be musically weighted hit zones, not a textbook sub-to-air analyser. Max corrected that the display should start around the kick/punch area and hit where average tracks look alive (kick/snare/vocal/guitar), while still using real captured audio:

```text
1  kick / punch floor     120-220 Hz
2  punch / low warmth     220-340 Hz
3  body / snare weight    340-520 Hz
4  vocal centre / mids    520-760 Hz
5  vocal bite / guitar    760 Hz-1.1 kHz
6  snare crack / presence 1.1-1.7 kHz
7  attack / clarity       1.7-2.7 kHz
8  sparkle / sizzle       2.7-5.0 kHz
```

This is musical weighting, not fake animation. Advanced presets can add sub-bass later, but the default APC visualiser should not waste early bars below ~120 Hz unless the source/system has meaningful sub content.

Swift/macOS implementation path:

- use direct audio-buffer analysis when SwarmDeck owns the sound source;
- use `ScreenCaptureKit`, CoreAudio, or a loopback device for system/music audio capture;
- use assistant/TTS output buffer analysis for AI voice mode;
- use Accelerate/vDSP for FFT;
- use CoreMIDI for APC LED output;
- target <40ms excellent, <80ms usable, <150ms borderline for live music visualisation.

Voice/conversation meter remains a useful extra bank for APC-style surfaces, but the default should visualise the AI assistant/TTS output only — not the room microphone. Microphone-driven bars pick up room noise, keyboard noise, feedback, and jitter. If a mic meter is ever added, make it a separate diagnostic mode.

AI voice output mode:

- activate via Shift + a RHS scene/function button;
- analyse the assistant audio buffer/file/stream being played;
- render the 8x8 matrix as a real VU/spectrum meter;
- bars rise bottom-to-top;
- green = normal output level;
- amber/orange = loud/speaking/warning;
- red at the top = clipping/too loud;
- flashing red = output/capture/playback failure;
- emit high-level events such as `voice.toggle`, `voice.cancel`, `voice.confirm_send`; do not make the MIDI bridge control audio internals directly.

Shift LED, if controllable via note 98, should be used as surface state:

```text
off = overview/default bank
green/solid = zoomed agent detail
amber/orange = alternate bank/page active
red/flashing = attention/blocker exists outside current view
```

Keep the rule: button presses request actions; LEDs are rendered from canonical workbench/agent/window state to avoid split-brain.

## SwarmDeck immediate iTerm/Codex control v0

For a useful pre-app bridge, map the original APC MINI clip-stop row to active iTerm/Codex/Hermes sessions.

Hardware mapping:

```text
clip-stop/red buttons 1-8         -> iTerm sessions 1-8
Shift + clip-stop/red buttons 1-8 -> iTerm sessions 9-16
```

Implementation lessons:

- Use iTerm2 AppleScript to list windows/tabs/sessions and focus a selected target.
- Freeze the iTerm session map at bridge startup so buttons do not reshuffle while the user is working; restart the bridge to refresh the map after window changes.
- Write the selected target to a JSON file so Alfred/other tools can compose/send later without needing the MIDI process to own text entry.
- In AppleScript helpers, use `ASCII character 9` for tab delimiters; the word `tab` may be emitted literally in some contexts and break parsers.
- When running Swift scripts with `swift script.swift`, do not rely on `CommandLine.arguments[0]` to locate sibling helper files; use `#filePath` or an explicit path.

Useful selection file shape:

```json
{
  "index": 9,
  "name": "term",
  "selectedAt": "2026-05-27T20:03:19Z",
  "session": 2,
  "source": "apc-mini-clip-stop",
  "tab": 1,
  "window": 5
}
```

Practical modes:

```text
focus   bring selected iTerm/Codex/Hermes session forward
select  only write selected target JSON for Alfred/other tools
chat    bring session forward for interactive chat-back mode
dictate focus target, then trigger dictation/transcription
```

Dictation should not block the hardware v0. Support a hook for existing Alfred/dictation workflows first, but expect an owned path may be cleaner:

```text
APC button/chord -> record audio -> Whisper/local model/Hermes transcription -> paste/send transcript to selected target
```

## SwarmDeck as a macOS menu-bar app

For this class of project, the durable product shape is a macOS menu-bar app, not a permanent terminal script. Keep scripts as fast hardware probes/test harnesses, then move proven internals into app services.

Suggested app services:

```text
CoreMIDIService      device discovery, button/fader input, LED output
ITermTargetService   list/focus/send to iTerm/Codex/Hermes sessions
SelectionStore       selected target JSON for Alfred/workflows
DictationService     external hook first; later owned Whisper/Hermes path
SurfaceRenderer      canonical workbench/task/window state -> LEDs
ModeController       focus, select, dictate, chat, daily task map, music EQ
```

Menu-bar popover should show device status, current bank/mode, target/session list, compact controller preview, dictation settings, and logs/debug output.

## a-eyes bridge location from this session

Project scaffold updated here:

```text
/Users/max/Documents/Code/a-eyes_mk2/a-eyes-workstreams/08-agent-output-console/prototype/apc-mini-bridge/
```

Key files:

```text
apcmini_protocol.py          original APC MINI constants/helpers
apcmini_original_layout.json verified VDMX/CoreMIDI map
scripts/apc_colour_sweep.swift zero-install LED velocity sweep
bridge.py                    dry-run/mido bridge scaffold
```

Keep the architecture split:

```text
hardware protocol constants -> MIDI bridge daemon -> local workbench control bus/state
```

Do not make the browser UI directly MIDI-aware unless WebMIDI is explicitly chosen later.

## Standalone workbench / surfacebench boundary

This session also established a durable product boundary for hardware-backed agent workbenches:

```text
parent project feed/artifacts -> adapter -> standalone workbench canonical state -> surfacebench/APC rendering
```

For Agent Eyes specifically, do not bury APC/controller code inside Agent Eyes long-term. Split the generic workbench out, put the controller layer inside the standalone workbench as `surfacebench`, and make Agent Eyes one adapter/input provider.

In this session the copy-first standalone seed was created at:

```text
/Users/max/Documents/Code/SwarmDeck/
```

Important seed structure:

```text
README.md
package.json
docs/                         generic workbench specs and split plan
web/                          copied web workbench prototypes
adapters/aeyes/               Agent Eyes feed adapter seed
surfacebench/apc-mini-bridge/ APC MINI bridge, docs, scripts, clean frame SVG
examples/                     sample feeds/state
```

Verification commands used:

```sh
cd /Users/max/Documents/Code/SwarmDeck
npm run check
npm run apc:dry-run
```

Naming lesson from this session: user likes imaginative names, but if naming starts delaying work, make the scaffold first. `SwarmDeck` is the current product/app direction; keep internal names literal (`workbench`, `surfacebench`, `adapters/aeyes`) so the architecture survives naming changes.

Swift vs web split:

```text
web workbench = dense visual operator console
Swift surface app = native CoreMIDI / voice / window bridge and compact controller preview
shared JSON state/control bus = contract between them
```

Use Swift/SwiftUI for CoreMIDI, menu-bar/floating utility, mic/voice/equalizer mode, and local window/process integration. Use web UI for the dense dashboard and design iteration.