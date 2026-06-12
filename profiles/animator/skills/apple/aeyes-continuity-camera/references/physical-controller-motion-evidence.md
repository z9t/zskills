# Physical controller motion evidence

Use this note when validating LED/controller animations with a-eyes or Continuity Camera.

## Lesson

A single empty-board still, or a contact sheet dominated by pre/post blank frames, does not communicate motion. It can even create false confidence because the capture technically succeeded while missing the actual lit interval.

For hardware animation critique, capture actual lit frames and make the evidence inspectable as motion.

## Recommended workflow

Prefer video for motion critique, then still bursts as a fallback or secondary proof.

### Primary: Continuity Camera video -> reduced motion keyframes

1. Announce the test: animation, style, duration/timing, and what Max should watch.
2. Record a short Continuity Camera video while the hardware animation runs.
3. Reduce the video to frames where the controller actually changes / LEDs are lit.
4. Filter out idle board frames and blurred autofocus repeats; keep only minimal pre-entry and tail-exit/settle context.
5. Build a numbered contact sheet and JSON packet from the selected frames.

For SwarmDeck/APC arrow animations, use:

```sh
cd /Users/max/Documents/Code/swarm-suite
python3 scripts/aeyes_video_motion_keyframes.py --direction right --style arcade --dwell-ms 130 --fps 12
```

This writes:

```text
runtime/aeyes-video-motion-*/camera.mov
runtime/aeyes-video-motion-*/motion-selected-keyframes.jpg
runtime/aeyes-video-motion-*/motion-video-packet.json
```

The reducer scores LED brightness, frame-to-frame movement, and controller-region sharpness. Use `motion-selected-keyframes.jpg` as the primary visual evidence, not an all-frames sheet dominated by blank or blurred frames.

### Secondary: real still burst while lit

1. Start the animation and trigger a burst of real a-eyes still captures while LEDs should be on.
2. Build a numbered contact sheet from the captures.
3. Classify each capture:
   - blank / pre-lit
   - useful lit keyframe
   - lit but blurred/repeated, proof only
   - tail-exit / blank settle proof
4. If too few stills land during the lit interval, do not conclude “too fast” unless the overlap test was actually attempted. Instead slow the animation deliberately (for example, increase dwell time) and rerun the burst.
5. Write a JSON/keyframe packet that points to the images and describes the motion role of each useful lit frame.

## Good evidence shape

```json
{
  "schema": "swarmdeck.aeyes.lit_motion_keyframes.v1",
  "source": "real a-eyes Continuity Camera still captures while animation was running",
  "animation": {
    "call": "animation arrow right --style arcade --dwell-ms 650",
    "direction": "right",
    "style": "arcade"
  },
  "contact_sheet": "/path/to/numbered-contact.jpg",
  "keyframes": [
    {
      "capture": 3,
      "image": "/path/to/phone.jpg",
      "visual_state": "first visible lit cells near left/bottom edge",
      "motion_role": "entry",
      "usefulness": "good keyframe"
    }
  ],
  "finding": "Captures 3-5 are useful lit motion keyframes; later captures are blurred/repeated proof only."
}
```

## Pitfalls

- Do not pad the evidence with many empty-board frames and treat that as motion proof.
- Do not say an animation is too fast for stills unless a still-overlap attempt has actually been run.
- Do not use stills taken only before or after LEDs light up as evidence that you visually inspected the animation.
- Do not infer that still capture is “too fast” or that an animation is fixed from command logs/frame math. First run the actual overlap or video capture and inspect lit frames.
- For tail-exit questions, blank frames are relevant only after showing the preceding lit tail leaving.
- When Max challenges whether you are using your eyes, switch immediately to recorded motion evidence (Continuity Camera video -> reduced lit/moving keyframes) and report observed frame numbers/states, not intentions.
