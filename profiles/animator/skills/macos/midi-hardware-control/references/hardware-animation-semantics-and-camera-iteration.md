# Hardware animation semantics and camera iteration

Session lesson from SwarmDeck/APC mini mk2 arrow transitions.

## Core correction

Do not design hardware animations purely from an imagined glyph. For directional transition cues, the glyph should usually point in the direction it moves:

- `animation arrow right` = `>` moving right
- `animation arrow left` = `<` moving left
- `animation arrow up` = `^` moving up
- `animation arrow down` = `v` moving down

A fixed `>` moving left/up/down is semantically wrong unless the user explicitly asks for a chevron object travelling independently of its pointing direction.

## Iteration pattern

1. Implement the smallest runnable animation with tunable parameters.
2. Run it on the real hardware, not just in code or in your head.
3. Capture or observe the actual result.
4. Compare timing/style variants before choosing the default.
   - Example variants tried: snap 120ms/frame, comet 240ms/frame, drift 360ms/frame, clean glyph 280ms/frame.
   - Snap was too abrupt; comet/drift were readable but visually cluttered; clean glyph at ~280ms/frame was clearer for the APC mini mk2 grid.
5. Amend the animation and run it again immediately.
6. When the user asks to assess live movement, run the sequence visibly now in the exact requested order rather than summarising previous evidence.

## Camera evidence caveat

Do not blame camera position if the visible requirement is simply cell-level legibility and every cell can be seen. Camera framing may affect polish, but it is not an excuse for failing to run all requested directions or for wrong animation semantics.

## Runtime/log hygiene

Keep runtime metadata/log labels aligned with the actual glyph. If left/up/down render `<`, `^`, `v`, do not leave logs saying `> glyph`; misleading logs make future validation harder.
