# Deck Bench 64-cell fullscreen smart expansion

Session-derived pattern for APC/Deck Bench-style live surfaces where the physical 8×8 grid should be the primary viewport, not a small dashboard component.

## User preference

For Deck Bench / SwarmDeck, Max wants the 64 cells to occupy essentially the whole screen. Mode-h lane triggers should remain as rails, but the board itself is the ground plane. Individual cells or groups should expand into nearby unused cells for terminals, screenshots, and test images. Use anime.js v4 smart layout/sorting/scaling transitions so surrounding cells keep spatial continuity.

## Layout shape

Prefer:

```html
<main class="live-shell board-fullscreen">
  <section class="hud-stage">...</section>
  <section class="lane-stage">
    <div id="laneHeaders" class="lane-headers">...</div>
    <div id="laneMatrix" class="lane-matrix">64 cells</div>
    <div id="laneNumbers" class="lane-numbers">1..8</div>
  </section>
</main>
```

CSS intent:

```css
body { margin: 0; overflow: hidden; }
.live-shell { position: fixed; inset: 0; height: 100dvh; width: 100vw; }
.hud-stage { position: absolute; inset: ...; z-index: 5; pointer-events: none; }
.lane-stage { height: 100%; display: grid; grid-template-rows: header matrix footer; }
.lane-matrix { display: grid; grid-template-columns: repeat(8, minmax(0, 1fr)); grid-template-rows: repeat(8, minmax(0, 1fr)); grid-auto-flow: dense; }
```

Keep the HUD compact and translucent. The board must read first.

## Interaction model

- Clicking/tapping a mode-h lane header/footer expands that lane/group.
- Clicking/tapping an individual cell selects that cell and collapses lane expansion.
- `1..8` keyboard shortcuts expand mode-h lane groups.
- `Escape` clears cell selection and group expansion.
- `f` can request fullscreen; `h` can keep the Safari browser-chrome helper behavior if present.

Important event pitfall: do not bind one generic `[data-lane]` click handler to both lane rails and matrix cells. Matrix cells also have `data-lane`; if the event bubbles to a broader handler it can immediately overwrite selected-cell HUD state with lane-group state. Bind rails separately and delegate matrix clicks from `#laneMatrix`.

## Smart empty-space footprint search

When a cell is selected, grow it into neighboring cells instead of using a modal overlay. The default conservative behavior is to treat non-empty cells as occupied. However, for Deck Bench/SwarmDeck live mode, Max specifically wants the selected active cell/group to become the main terminal/output surface when there is only one active item or when there is room. In that case the selected cell may push/cover neighboring cells and render the terminal window directly inside the 8×8 grid.

Do not leave the selected cell as a tiny colored tile with the terminal text only in the HUD. If the user says "cell 2 / mode-h 2" or similar, that cell group is the output window.

Recommended footprint priority:

```js
const sizes = [
  [4, 3], [3, 3], [4, 2], [3, 2],
  [2, 3], [2, 2], [2, 1], [1, 2], [1, 1],
];
```

For each candidate, calculate a valid footprint start col/row around the selected cell, then keep the first footprint whose cells are in-bounds and either the selected note, empty, or allowed to be pushed for the selected output surface. Hide covered cells with `.cell-covered`; assign the selected cell `grid-column: <footprintStartCol> / span <colSpan>` and `grid-row: <footprintStartRow> / span <rowSpan>`.

Pitfall: do not always anchor the expanded cell at the selected note's own grid row/column. Bottom-row notes will produce invalid layouts like `row 8 / span 3`. Store the calculated footprint start position and use that for the expanded cell.

```js
function canUseFootprint(origin, colSpan, rowSpan, cells) {
  for (let row = origin.row; row < origin.row + rowSpan; row++) {
    for (let col = origin.col; col < origin.col + colSpan; col++) {
      const note = gridToNote(col, row);
      const state = cells[note]?.state || 'empty';
      if (note !== selectedNote && state !== 'empty') return false;
    }
  }
  return true;
}
```

## Expanded content renderer

Expanded cells should be able to show either terminal text or image/test evidence.

Use image rendering when a value looks like `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, or `.svg` from fields like:

- `cell.image`
- `cell.imageUrl`
- `cell.screenshot`

Otherwise render text from:

- `runtime.terminalOutput`
- `runtime.selectedOutput`
- `runtime.message`
- `runtime.controllerInputMessage`
- `cell.detail`
- `cell.summary`

For selected/active cells, prefer runtime terminal/output text over the cell's short detail/summary when the cell has expanded room. This makes the selected cell group itself become the terminal window instead of duplicating a small milestone note inside the expanded surface.

Escape HTML before inserting terminal text. Missing `escapeHtml()` caused a real interaction-time ReferenceError; add it before shipping.

## anime.js v4 layout use

Create layout objects for lane headers, matrix cells, and lane numbers. On every cell/group expansion:

```js
layouts.forEach((layout) => {
  layout.update(() => applyLaneWeights(targetLane, expanded), {
    duration: 620,
    ease: 'out(4)',
    playbackEase: 'out(2)',
  });
});
```

Important anime.js v4 pitfall: do not pass unverified `swapAt: { scale: [...], opacity: [...] }` objects into `layout.update()`. In the Deck Bench browser run that shape threw `TypeError: s.match is not a function` inside the vendored anime.js v4 build. Use `createLayout()`/`layout.update()` for FLIP-style position/size continuity, and use separate `animate()` calls for decorative/choreographic details:

```js
animate(expandedCell, { scale: [0.965, 1.018, 1], opacity: [0.88, 1], duration: 820, ease: 'out(4)' });
animate(expandedCell.querySelector('.cell-detail'), { opacity: [0, 1], y: [18, 0], scaleY: [0.82, 1], duration: 760, delay: 150, ease: 'out(4)' });
animate('.cell-covered', { opacity: [0.68, 0], scale: [0.98, 0.54], delay: 560, duration: 420, ease: 'inOut(3)' });
animate('.matrix-cell:not(.cell-expanded):not(.cell-covered)', { scale: [1, 0.94, 1], delay: stagger(5, { grid: [8, 8], from: selectedCellIndex }), duration: 620, ease: 'out(3)' });
```

Critical pitfall from review: `grid-column: span N` / `grid-row: span N` alone can still feel like CSS pretending if the 8 grid tracks remain equal. For Max's Deck Bench “swallow vertically” ask, the selected footprint must also reweight the actual CSS grid tracks inside the anime.js `layout.update()` callback. Expanded footprint rows/columns get large fractions; surrounding rows/columns compress.

Example:

```js
function applyLaneWeights(selectedLane, expanded) {
  const footprint = state.selectedNote != null ? state.expansionFootprint : null;
  const columns = Array.from({ length: 8 }, (_, i) => {
    const col = i + 1;
    if (footprint) {
      const inside = col >= footprint.col && col < footprint.col + footprint.colSpan;
      return inside ? 'minmax(0, 2.25fr)' : 'minmax(0, .52fr)';
    }
    if (!expanded) return 'minmax(0, 1fr)';
    return col === selectedLane ? 'minmax(0, 1.9fr)' : 'minmax(0, .72fr)';
  }).join(' ');

  const rows = Array.from({ length: 8 }, (_, i) => {
    const row = i + 1;
    if (footprint) {
      const inside = row >= footprint.row && row < footprint.row + footprint.rowSpan;
      return inside ? 'minmax(0, 3.15fr)' : 'minmax(0, .18fr)';
    }
    return 'minmax(0, 1fr)';
  }).join(' ');

  for (const id of ['laneHeaders', 'laneMatrix', 'laneNumbers']) {
    document.getElementById(id).style.gridTemplateColumns = columns;
  }
  document.getElementById('laneMatrix').style.gridTemplateRows = rows;
}
```

Verify the effect with measured rectangles, not by eyeballing class names. A successful selected terminal surface should be much taller than ordinary cells. After the skinny-rail refinement, measured values were roughly:

- before expansion: ordinary cells around `48px` tall
- after expansion: compressed top cells around `6–7px` tall
- side cells inside expanded rows around `32px` tall when clamped to 50%
- expanded terminal around `1000×393`

For the skinny-rail feel, clamp non-expanded cells during smart expansion:

```css
.lane-matrix.smart-expanded { --lane-gap: clamp(2px, .36vw, 6px); }
.lane-matrix.smart-expanded .matrix-cell:not(.cell-expanded) {
  align-self: center;
  height: 50%;
  min-height: 6px;
  padding-block: 0;
  border-radius: 999px;
}
.lane-matrix.smart-expanded .matrix-cell:not(.cell-expanded) .cell-state { display: none; }
.lane-matrix.smart-expanded .matrix-cell:not(.cell-expanded) .cell-note { font-size: clamp(8px, .9vw, 12px); }
.matrix-cell.cell-covered {
  opacity: 0 !important;
  visibility: hidden;
  transform: scale(.5) !important;
  pointer-events: none;
}
```

Visual pitfall: if covered cells are only opacity-animated, they can appear as brown/colored ghost blobs inside the terminal panel during or after the swallow. Finish by forcing covered cells hidden after the animation or with the `.cell-covered` rule above.

Also animate the selected cell / matrix with a small pulse or stagger. The goal is spatial continuity, not decoration.

## Verification

Minimum checks:

```sh
node --check deck-bench/live-mode.js
curl -s -o /tmp/check -w '%{http_code}' http://127.0.0.1:8787/deck-bench/live-mode.html
```

Browser checks:

```js
window.__deckBenchErrors = [];
window.onerror = (m, src, line, col, err) => {
  window.__deckBenchErrors.push({ m: String(m), src, line, col, err: String(err?.stack || err || '') });
};
window.onunhandledrejection = (e) => {
  window.__deckBenchErrors.push({ m: 'rejection', err: String(e.reason?.stack || e.reason || '') });
};

({
  matrix: document.querySelectorAll('.matrix-cell').length,
  cols: getComputedStyle(document.getElementById('laneMatrix')).gridTemplateColumns.split(' ').length,
  rows: getComputedStyle(document.getElementById('laneMatrix')).gridTemplateRows.split(' ').length,
})
```

Expected: `matrix: 64`, `cols: 8`, `rows: 8`.

Click an empty cell and verify:

- `.cell-expanded` exists.
- `style.gridColumn` / `style.gridRow` show a span larger than 1 when nearby empty cells exist.
- `.cell-covered` count matches covered empty cells.
- HUD title says `cell N · mode-h M` with `M = (note % 8) + 1`.
- No console errors.

For browser module caching during iteration, cache-bust the script URL (`live-mode.js?v=...`) or Safari may keep an older module even after file edits.
