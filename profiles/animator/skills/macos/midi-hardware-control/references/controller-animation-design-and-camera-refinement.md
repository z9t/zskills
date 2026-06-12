# Controller animation design and camera refinement

Use this when designing LED animations for 8x8 MIDI controllers such as APC mini mk2.

## Lesson

Do not design LED animation semantics purely in your head. Make a concrete animation, run it on hardware, record multiple frames, inspect the sequence, then revise.

## Baseline versus expressive variants

Keep a readable baseline rather than overwriting it:

- `directional` / basic: minimal glyph, clear UI transition, low visual noise.
- `arcade` / expressive: more game-like, uses anticipation, smear/trail, spark accents, and impact flash.

This lets future workflows choose clarity or excitement instead of forcing one compromise.

## Arrow semantics

Arrows should usually point in the direction they move:

- right: `>` moves right
- left: `<` moves left
- up: `^` moves up
- down: `v` moves down

A fixed `>` moving left/up/down is semantically wrong unless the task explicitly asks for a cursor/chevron travelling independently of pointing direction.

## Camera refinement loop

1. Announce the test and exact order before running if the user is watching.
2. Run bounded variants, not one imagined final.
3. Record a short camera video for each variant.
4. Extract contact sheets at multiple frames per second, e.g. `ffmpeg -i in.mov -vf "fps=3,scale=640:-1,tile=4x4" out-contact.jpg`.
5. Inspect frame progression for readability, not only a single still.
6. Amend speed, trail density, colour roles, glyph shape, or timing based on what the frames show.
7. Run the final candidate in all directions, in the user-specified order, for direct human assessment.

## Timing observations from APC mini mk2 arrow work

For 8x8 arrow transitions:

- 125ms/frame: exciting but too easy to miss in sampled camera frames.
- 165ms/frame: good arcade compromise — lively but still readable.
- 210ms/frame: readable but less snappy.
- 280ms/frame: good clear baseline directional timing.

Horizontal arrows often read better than vertical arrows because they can use more anchor positions on a 5x5 glyph inside an 8x8 grid. If up/down feel too burst-like, try a smaller 3x3 arrow/sprite or a leading-head-plus-trailing-dots design to gain more vertical travel frames.

## Visual design tricks from basic-game constraints

On tiny LED grids, excitement can come from classic sprite techniques rather than more pixels:

- anticipation/pullback before launch
- squash/expand or smaller/larger glyph frames
- motion smear/trailing ghosts
- bright head with dimmer body/tail
- perpendicular spark accents
- impact flash on arrival
- clear semantic colour roles; avoid warning-looking red/orange unless the transition means danger

Use these as optional variants. Do not bury the simplest readable state under effects.
