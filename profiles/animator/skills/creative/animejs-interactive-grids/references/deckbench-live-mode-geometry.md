# Deck Bench live-mode geometry fixes

Use this note when a Deck Bench / SwarmDeck live-mode terminal expansion technically works but the surrounding grid looks awkward: cells become dog tags, rails drift, or the selected terminal footprint feels lopsided.

## Symptoms observed

- User on iPad saw a different route/port than the local browser test. Local `127.0.0.1:8787` was not enough; the iPad-visible server was on LAN IP and another port.
- Non-expanded cells beside a tall terminal looked like “dog tags”: short pills centered vertically inside fat rows, leaving visible gaps.
- Top rows looked skinny but uneven; side cells looked like isolated tags; bottom looked more consistent.
- Expanded terminal inherited `.flash` animation and pulsed opacity/filter after expansion.
- The terminal footprint for a bottom-left selected cell was anchored one column too far right, leaving a stray left rail.

## Fix pattern

1. Verify the actual device URL and loaded assets.
   - Use the Mac LAN IP for iPad, not `127.0.0.1`.
   - Confirm the server port the iPad can reach.
   - Confirm loaded `live-mode.css?v=...` and `live-mode.js?v=...` from the served HTML.

2. Measure the geometry after the exact click.
   - `getBoundingClientRect()` for: expanded cell, top cells, side cells, bottom cells, covered cells.
   - `getComputedStyle(laneMatrix).gridTemplateRows` and columns.
   - Browser errors/unhandled rejections after interaction.

3. Avoid the dog-tag clamp.
   - Bad quick fix:
     `height: 50%; align-self: center; min-height: 6px;`
   - Better for the expanded state:
     `align-self: stretch; height: auto; min-height: 0;`
   - Make gaps tiny and deliberate, e.g. `--lane-gap: clamp(1px, .18vw, 3px)`.

4. Rebalance weights rather than shaving each cell blindly.
   - For the session’s 8x8 board, a better terminal frame used approximately:
     - expanded cols: `minmax(0, 2.1fr)`
     - side cols: `minmax(0, .62fr)`
     - expanded rows: `minmax(0, 2.9fr)`
     - top/bottom rows: `minmax(0, .26fr)`
   - These are not universal constants; use them as a starting point and measure again.

5. Center/clamp the footprint around the selected cell.
   - Instead of always starting the footprint at `pos.col` / `pos.row`, use:
     - `startCol = clamp(pos.col - Math.floor((colSpan - 1) / 2), 1, 9 - colSpan)`
     - `startRow = clamp(pos.row - Math.floor((rowSpan - 1) / 2), 1, 9 - rowSpan)`
   - This prevents a bottom-left selected cell from leaving an accidental rail on the left side of a large terminal.

6. Stop inherited flash/pulse on expanded cells.
   - Expanded terminal should stay optically stable:
     - `animation: none !important;`
     - `opacity: 1 !important;`
     - `filter: none !important;`

## Verification target

After clicking the selected live-mode cell, aim for:

- Terminal starts flush with the intended board edge.
- Top rows are even skinny rails.
- Side cells form deliberate vertical edge strips, not centered dog tags.
- Covered cells are hidden, no ghosts inside the terminal.
- Terminal opacity is solid.
- No browser JS errors after click.
