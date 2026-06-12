# Hardware Animation Iteration Pattern

Use this when designing LED/controller animations on physical hardware (APC mini mk2, APC MINI, SMC-PAD, etc.).

## Core lesson

Do not invent a glyph/timing in your head and call it done. Build a baseline, run it on the real controller, capture multiple frames/video, inspect the actual movement, then refine.

## Workflow

1. Preserve a simple baseline style first.
   - Name it clearly, e.g. `directional`, `basic`, or `baseline`.
   - Do not overwrite it while experimenting.
2. Add a more expressive version separately.
   - Example style names: `arcade`, `pulse`, `comet`, `scanline`.
   - Keep the baseline callable for legibility and regression checks.
3. Make the animation semantically correct.
   - Arrows usually point in the direction they move.
   - Right: `>` moving right.
   - Left: `<` moving left.
   - Up: `^` moving up.
   - Down: `v` moving down.
4. Use the full available surface when requested.
   - Left/right: move across full width, scanning rows/bands top-to-bottom.
   - Up/down: move across full height, scanning columns/bands left-to-right.
5. Use old-game tricks for excitement on low-resolution grids.
   - Anticipation/pullback frame before launch.
   - Motion smear / trailing ghost.
   - Bright head plus lower-intensity body/tail.
   - Small sparkle accents around the head.
   - Impact flash at destination.
6. Camera-verify with multiple frames, not a single still.
   - Record short video or repeated timed frames.
   - Generate contact sheets (`fps=2` or `fps=3`) to assess movement sequence.
   - Compare timing variants side by side (e.g. 125ms, 165ms, 210ms per frame).
7. Report what the capture shows, not what the code intended.
   - If the contact sheet shows only one visible lit frame, it is too fast.
   - If the trail hides the glyph, it is too cluttered.
   - If up/down has too few positions, use smaller glyphs or full-height scans.

## Example command shape

```sh
animation arrow right --style directional
animation arrow right --style arcade
animation arrow up --style arcade --dwell-ms 95
```

## Pitfalls

- Do not blame camera framing if every cell is visible; use what is visible and assess the actual grid state.
- Do not treat logs as visual proof. Logs only prove messages were sent.
- Do not claim a movement was shown if only one direction/style was actually observed.
- Do not leave an expressive version as the only option; readable baseline and expressive variant serve different purposes.
- Avoid warning-looking colours such as red/orange in transition animations unless the transition is meant to indicate a problem.
