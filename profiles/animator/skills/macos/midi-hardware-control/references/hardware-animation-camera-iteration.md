# Hardware animation camera iteration

Use this when creating transition/status animations on physical MIDI controllers (APC mini mk2, APC MINI, SMC-PAD) where timing/readability matters.

## Lesson

Do not design LED animations only from imagined grid geometry. Create several bounded variants, record them with the physical camera, inspect contact sheets/video, then amend the default based on what is actually visible.

## Workflow

1. State the exact test before running it: animation name, expected direction, duration, and where to watch.
2. Implement tunable parameters first, not a hard-coded final:
   - style: e.g. `glyph`, `snap`, `comet`, `drift`
   - dwell/frame duration
   - linger/final hold
   - palette roles (head/body/tail)
3. Run multiple short variants, each <= the user's duration limit.
4. Record physical camera video when motion matters; stills alone can miss timing.
5. Generate contact sheets from video for quick comparison.
6. Inspect what the camera shows:
   - Is the glyph/shape readable?
   - Does direction read from frame progression?
   - Is it too abrupt, too slow, or visually cluttered?
   - Do colours imply the wrong semantic state (e.g. red/orange warning during a neutral transition)?
   - Is camera framing too high/low/soft to judge?
7. Amend the runner/config based on the watched evidence, then run the final directions and validate.

## Example findings from APC mini mk2 arrow transitions

For a `>` glyph transition:

- `snap` around 120ms/frame was too abrupt; camera contact sheets caught only a small part of the animation.
- `comet` around 240ms/frame was readable but tail echoes cluttered the `>`.
- `drift` around 360ms/frame was readable but felt heavy/slow and visually chunky.
- Clean `glyph` around 280ms/frame was the best balance.
- A red/orange-looking tail made a transition look like a warning state; prefer neutral yellow body/tail with a green active head unless the animation is actually signalling a problem.

## Verification pattern

Use real output plus logs, not just code compilation:

```sh
# example shape; adapt paths/device names per project
ffmpeg -f avfoundation -framerate 30 -video_size 1280x720 -i "1:none" -t 4.2 out.mov &
sleep 0.9
animation arrow right --style glyph --dwell-ms 280 --linger-ms 260
wait
ffmpeg -y -i out.mov -vf "fps=2,scale=640:-1,tile=4x3" out-contact.jpg
```

Then inspect the contact sheet/video and revise. If the camera framing is poor, say so and rerun closer/lower before making fine timing claims.
