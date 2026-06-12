# SwarmDeck physical animation evidence notes

Use this when validating APC mini mk2 / SwarmDeck LED animations with Continuity Camera video.

## Useful evidence shape

A capture is acceptable only when it contains multiple useful lit frames or a clear lit progression, plus enough context to see entry/settle. Good artifacts:

- `camera.mov`
- `motion-video-packet.json`
- `motion-selected-keyframes.jpg`
- `all-sampled-frames.jpg` when selection fails or needs visual audit

Treat `selected_count: 0` as failed physical evidence, even if the animation command log succeeded. The command/runtime path may be healthy while the camera/autofocus/crop failed to see the LEDs.

## Validation sequence for SwarmDeck transition work

1. Add or update a validator before implementation when adding a new transition family. Example class: verify every configured non-animation mode has a catalog entry, and every canonical lighting state has a state-transition entry.
2. Run the validator once and preserve the red failure.
3. Implement CLI/runtime/catalog changes.
4. Run static validation:
   - `python3 -m json.tool configs/swarmdeck-animations.config.json`
   - `python3 -m json.tool configs/swarmdeck-runtime-state.sample.json`
   - `python3 -m py_compile scripts/validate_swarmdeck_animations.py scripts/aeyes_video_motion_keyframes.py`
   - `python3 scripts/validate_swarmdeck_framework.py`
   - `python3 scripts/validate_swarmdeck_animations.py`
   - `cd swarm-deck && npm run check`
5. Run short CLI smoke tests against APC mini mk2 and confirm runtime `HTTP 200` posts.
6. Capture representative physical evidence; do not require every combinatorial mode/state if representative accepted evidence plus command/runtime smoke tests cover the family.

## Pitfalls from live runs

- Swift animation smoke tests can dirty `configs/swarmdeck-runtime-state.sample.json` by posting animation IDs as `currentMode` (for example `animation_state_to_complete`). Before final validation, reset `currentMode` to a configured mode such as `focus`, or the framework validator fails with `runtime currentMode not in mode list`.
- Swift cold start can delay useful LED output into the camera autofocus window. Warm the Swift path with a quick run or rerun with longer `--duration` and slower `--dwell-ms` before judging the animation.
- A slow rerun helps only if focus is stable. If all-sampled frames are blurred, do not accept them; record the command/runtime success separately from physical evidence.
- Red/blocked evidence may be harder for the current camera scoring/crop to select than green complete-state evidence. Inspect `all-sampled-frames.jpg` before deciding whether the animation or the capture failed.
- Always document accepted and rejected captures honestly. A failed capture with `selected_count: 0` is useful as a pitfall, not as proof.

## Report wording

Separate these three things in the final report:

- Static validation passed.
- CLI/runtime smoke test passed.
- Physical camera evidence accepted or rejected.

Do not let a successful command log substitute for visual evidence. The audience feels the lie; the machine does too.
