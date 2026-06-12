---
name: aeyes-continuity-camera
description: Use when Max wants Hermes to capture a real local physical-camera image via iPhone Continuity Camera using the a-eyes script, then pass the saved JPEG into vision analysis. This is the local MVP for physical-camera feedback, not proof of iPad hardware capture.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [a-eyes, continuity-camera, iphone, vision, macos, physical-feedback]
    related_skills: [cross-device-visual-feedback]
---

# A-Eyes Continuity Camera Capture

## Overview

Use this workflow when Max wants a quick physical-camera feedback loop from Hermes/macOS using iPhone Continuity Camera. The agent runs the a-eyes capture script, reads the JSON output, takes the returned `artifact.absolute_path` or `artifact.path`, and passes that JPEG path to vision analysis.

This is the local physical-camera MVP via iPhone Continuity Camera. It is not proof of iPad hardware capture. For actual iPad camera hardware, use the Pushcut/iPad path once that downstream card is complete.

## When to Use

- Max asks to use the phone camera / Continuity Camera as eyes for Hermes.
- The task requires seeing physical hardware, a desk setup, controller LEDs, paper, or another real-world object.
- The user mentions `a-eyes`, `continuity-camera-capture.mjs`, or `Michael’s iPhone Camera`.

Do not use this as evidence that iPad camera hardware capture works. The script may list iPhone Continuity Camera and desk-view devices, but iPad hardware capture is a separate Pushcut/Shortcut/webcam-bridge route.

## Project Location

```sh
cd /Users/max/Documents/Code/a-eyes_mk2/a-eyes
```

## Check Cameras First

```sh
node scripts/a-eyes-continuity-camera-capture.mjs --list-devices --json
```

Expected verified device from 2026-05-31:

```text
Michael’s iPhone Camera
```

The listing also includes provider strategy metadata. Important fields:

```text
preferred_device: iphone-continuity-camera
remote_provider: pushcut-ipad-camera
ipad_visible_to_avfoundation: false
ipad_hardware_route: pushcut-shortcut-or-webcam-bridge
```

## Capture Command

```sh
cd /Users/max/Documents/Code/a-eyes_mk2/a-eyes

node scripts/a-eyes-continuity-camera-capture.mjs \
  --json \
  --device-name "Michael’s iPhone Camera" \
  --run-dir ../a-eyes-runs/continuity-camera-$(date -u +%Y%m%d-%H%M%S)
```

The command creates:

```text
<run-dir>/captures/phone.jpg
<run-dir>/manifest.json
```

## Agent Parsing Rule

Read the JSON output. The capture script has returned both nested and top-level shapes in real sessions, so handle both.

Prefer nested legacy shape when present:

```text
artifact.absolute_path
```

Fallback nested:

```text
artifact.path
```

Also support top-level artifact shape:

```text
absolute_path
artifact_path
metadata_path
```

If `absolute_path` is present at top level, use it directly. If only top-level `artifact_path` is present, resolve it relative to the run directory before passing the image to vision analysis.

Python extraction example for both known output shapes:

```sh
python3 - <<'PY'
import json, pathlib
j=json.load(open('/tmp/aeyes-continuity-camera-latest.json'))
if 'artifact' in j:
    print(j['artifact'].get('absolute_path') or j['artifact']['path'])
else:
    p = j.get('absolute_path') or j.get('artifact_path')
    print(pathlib.Path(p).expanduser())
PY
```

## Verified Commands from Live Session

Device listing succeeded:

```sh
cd /Users/max/Documents/Code/a-eyes_mk2/a-eyes
node scripts/a-eyes-continuity-camera-capture.mjs --list-devices --json
```

Capture succeeded:

```sh
cd /Users/max/Documents/Code/a-eyes_mk2/a-eyes
run_dir="../a-eyes-runs/continuity-camera-$(date -u +%Y%m%d-%H%M%S)"
node scripts/a-eyes-continuity-camera-capture.mjs \
  --json \
  --device-name "Michael’s iPhone Camera" \
  --run-dir "$run_dir" | tee /tmp/aeyes-continuity-camera-latest.json
```

Verified fresh output from 2026-05-31:

```text
/Users/max/Documents/Code/a-eyes_mk2/a-eyes-runs/continuity-camera-20260531-034923/captures/phone.jpg
```

Verified prior QA output:

```text
/Users/max/Documents/Code/a-eyes_mk2/a-eyes-runs/qa-continuity-camera-20260531-125417/captures/phone.jpg
```

Both are real JPEG captures. The fresh run produced a 1920x1080 JPEG and a manifest.

## Verification Checklist

After capture, verify:

```sh
python3 - <<'PY'
import json, pathlib, subprocess
j=json.load(open('/tmp/aeyes-continuity-camera-latest.json'))
img=pathlib.Path(j['artifact'].get('absolute_path') or j['artifact']['path'])
manifest=pathlib.Path(j['manifest_path'])
print('img', img)
print('img_exists', img.exists(), 'bytes', img.stat().st_size if img.exists() else None)
print('manifest_exists', manifest.exists(), 'bytes', manifest.stat().st_size if manifest.exists() else None)
print('sha256', j['artifact']['sha256'])
subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight',str(img)], check=False)
PY
```

Expected successful shape:

```text
img_exists True
manifest_exists True
pixelWidth: 1920
pixelHeight: 1080
```

Then call vision analysis on the image path.

## Known Caveat

Use this as the local physical-camera MVP via iPhone Continuity Camera. It is not proof of iPad hardware capture. For actual iPad camera hardware, use the Pushcut/iPad path once that downstream card is complete.

For hardware LED validation, a single still image can verify that the controller is visible and that solid LEDs are visible, but it may miss flashing LEDs if the shutter lands during their off phase. Do not claim flashing timing from one still; use prior direct hardware observation, multiple timed captures, or video for flash validation.

## A-Eyes Mk2 / Mk3 Motion Preview Runner

When Max says `a-eyes mk2`, or asks about moving content, animations, keyframes, long exposure, composition timing, flashing LEDs, or animated UI proof, do **not** rely only on the Continuity Camera still workflow. Use the a-eyes Mk2/Mk3 preview runner where possible:

```sh
cd /Users/max/Documents/Code/a-eyes_mk2/a-eyes
A_EYES_BROWSER_CHANNEL=chrome node scripts/aeyes-preview.mjs <file-or-url> \
  --run-id <safe-run-id> \
  --duration-ms 2200 \
  --sample-interval-ms 400 \
  --viewport 1280x900 \
  --no-pidge
```

Why `A_EYES_BROWSER_CHANNEL=chrome`: in the runner profile, Playwright may resolve its bundled browser under `~/.hermes/profiles/runner/home/Library/Caches/ms-playwright/` and fail if the browser payload is not installed. System Chrome exists at `/Applications/Google Chrome.app/...`, and channel `chrome` worked in validation.

Successful validation from 2026-05-31:

```text
Target:
/Users/max/Documents/Code/a-eyes_mk2/sketches/ipad-game-state-ladder/01-arcade-ladder/index.html

Run:
/Users/max/Documents/Code/a-eyes_mk2/a-eyes-runs/mk3-preview/swarmdeck-animation-capability-smoke

Output:
keyframe_count: 2
delta_crop_count: 13
delta_engine: pixel-png-v0
manifest: manifest.json
pidge_packet: pidge-packet.json
changed regions: summaries/changed-regions.jsonl
```

Use this runner for animated compositions and motion feedback because it captures:

```text
frames/                       keyframes
summaries/changed-regions.jsonl
summaries/console-summary.json
deltas/                       changed-region crops
manifest.json
pidge-packet.json
```

For physical controller animation refinement, do **not** rely on empty-board stills or first/last screenshots as evidence of motion. Capture during the lit interval. For SwarmDeck/APC mini mk2 transition work, also consult `references/swarmdeck-physical-animation-evidence.md` for the validation/evidence sequence, runtime-sample reset pitfall, and accepted-vs-rejected capture reporting pattern. When the work adds mode-button identity, tap/press/hold semantics, or modifier-hold/chord animations, also consult `references/swarmdeck-mode-modifier-animation-evidence.md` so catalog semantics, validators, CLI/Swift vocabulary, and strict physical evidence stay aligned. Use one of two evidence modes:

1. **Still-burst keyframes while lit**: start the hardware animation, trigger multiple a-eyes Continuity Camera still captures while LEDs are actually on, build a numbered/contact sheet, and classify each still as blank/pre-lit, useful lit keyframe, or weak blurred/repeated proof. If default-speed stills catch lit cells, use them; if too few useful frames land, deliberately slow the animation (e.g. larger dwell) and rerun. Do not claim the animation is too fast for stills until this overlap test has actually been run.
2. **Short video + extracted keyframes**: record the hardware with AVFoundation/Continuity Camera, then extract frame sequences with ffmpeg, e.g. `ffmpeg -i in.mov -vf "fps=3,scale=640:-1,tile=4x4" out-contact.jpg`. Assess movement from the frame progression and revise timing/effects before claiming the animation is good.

For SwarmDeck's `scripts/aeyes_video_motion_keyframes.py`, check local Python compatibility before a long capture loop. On Max's macOS system Python, `Pillow` may need `python3 -m pip install --user Pillow`, and code should use `datetime.timezone.utc` rather than Python 3.11-only `datetime.UTC`. For acceptance-grade physical LED evidence, prefer the strict video mode: `python3 scripts/aeyes_video_motion_keyframes.py --animation-command 'mode enter focus' --evidence-mode strict --run-dir runtime/<run-id>`. Strict mode warms the Swift/MIDI path, records pre-roll, samples at higher FPS, writes acceptance metadata to `manifest.json`/`motion-video-packet.json`, and rejects evidence below the minimum selected-frame count. If selected keyframes are empty while all-frames show the controller, inspect `all-sampled-frames.jpg`: bright monitor text or autofocus blur can defeat LED scoring. Tighten the controller crop or rerun slower/sharper; do not accept `selected_count: 0` as evidence. For Swift-driven hardware animations, also consider cold-start timing: the first invocation of a Swift script can delay LED output until after the useful camera/focus window; strict mode is now the default recommended mitigation.

For either mode, the useful deliverable is motion evidence: multiple consecutive lit frames, preferably numbered, plus a JSON/keyframe packet describing what each lit frame shows. Blank frames are only useful as tail-exit/settle proof after the lit sequence, not as the main evidence. See `references/physical-controller-motion-evidence.md` for the still-burst JSON shape and pitfalls.

Important distinction:

```text
Continuity Camera still = physical real-world evidence, good for desk/controller visibility.
A-eyes Mk2/Mk3 preview = moving/browser composition evidence, good for animation timing, keyframes, and changed regions.
```

For physical flashing LEDs, prefer either repeated timed stills/video/long-exposure capture if supported by the physical camera path, or pair the hardware command log with multiple captures. A single still can miss flashing cells.

When validating a controller + companion web/iPad page, do not use the camera merely to prove that the camera works or that the page renders. The useful capture shows the physical controller lights changing and the related web/iPad feedback page connected to the same runtime state. If the page is on an iPad or second device, ensure it uses the Mac's LAN URL rather than `127.0.0.1`, since localhost on that device is not the Mac.

When validating a hardware controller plus a web/config feedback page, frame and verify the **coupled system**, not just one side. The physical camera shot should include the lit controller and, when the user expects it, the connected page. If the page in the camera says it cannot connect, do not treat a separate local/headless browser screenshot as combined proof; fix the visible page first. Common pitfall: `127.0.0.1` on an iPad/phone points to that device, not the Mac. Bind the server to `0.0.0.0`, use the Mac LAN IP URL on the device, then rerun the light+web sequence.

## What Did Not Work

- Treating Continuity Camera success as proof of iPad hardware capture is wrong. The provider strategy explicitly reports `ipad_visible_to_avfoundation: false` and points iPad hardware to the Pushcut/Shortcut/webcam-bridge route.
- Do not skip reading the JSON output. The run directory is timestamped; derive the image path from `artifact.absolute_path` or `artifact.path`, not from a guessed path.
