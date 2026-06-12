# Adaptive grid motion for existing app surfaces

Use this reference when designing browser UI where one item expands, leaves, or changes size and the surrounding grid must intelligently rescale instead of jumping.

## Pattern

1. Inspect the existing app and data first.
   - Use real runtime/config JSON when available.
   - Keep the visual grid aligned with any physical/source geometry the user cares about.
   - Do not invent a detached standalone demo if the user asked to put it into the app.

2. Pin anime.js v4 when the user asks for anime.js smart layout behavior.
   - Verify the current v4 package/version rather than relying on memory.
   - Prefer a vendored or package-managed exact version, e.g. `animejs@4.4.1`, when reproducibility matters.
   - Import from the v4 ESM build: `animate`, `stagger`, and `createLayout`.

3. Use AutoLayout for FLIP-like adaptive resizing.
   - Create layout scopes around the containers whose children should remain in-flow.
   - Avoid putting the whole application shell under one layout if only columns/cards/cells should animate; broad roots can temporarily force containers into absolute/block layout and disturb CSS grid.
   - For multiple aligned rows (headers, matrix cells, footer labels), create one `createLayout` per row/container and update them together.

4. Apply the actual state change inside `layout.update(() => { ... })`.
   - Change grid-template-columns/classes in the callback.
   - Then let anime.js animate the old-to-new layout.
   - Keep CSS grid as the source of truth; anime.js should interpolate between valid layouts, not replace the layout model.

5. Verify with both behavior and measurements.
   - Browser-load the route and check console errors.
   - Trigger expansion/collapse by clicking and keyboard shortcuts.
   - Inspect `getComputedStyle(container).display` and `gridTemplateColumns` after the animation.
   - Measure representative child widths to confirm the selected column actually expanded and neighboring columns shrank.

6. For fullscreen/tablet companion surfaces, add browser-chrome escape hatches, but assume iPad Safari may ignore buttons.
   - Provide an explicit Fullscreen control and keyboard shortcut (`requestFullscreen({ navigationUI: 'hide' })` where supported), but treat it as progressive enhancement; iPad Safari often refuses arbitrary page fullscreen outside installed/PWA-like contexts.
   - Do not rely only on a "hide browser bar" button. Safari commonly needs a real user scroll gesture to collapse tabs/address bars.
   - Prefer a sticky live surface plus a small trailing scroll spacer: keep the main companion UI `position: sticky; top: 0; height: 100dvh`, add ~80–100px of scrollable space after it, and let the user swipe upward slightly. Programmatic `scrollTo` can still help on desktop/Chrome, but manual scroll must work if JS chrome-hiding is ignored.
   - Keep controls small/fading and outside the core composition, but reachable. If fullscreen is unsupported, show a brief hint instead of silently doing nothing.
   - Terminal/output panes should be information-dense and useful: avoid billboard headings and oversized monospace text; tune heading/output type after visual inspection on the actual target viewport.

## Example sketch

```js
import { animate, createLayout, stagger } from './vendor/animejs-4.4.1.esm.min.js';

const layouts = [
  createLayout('#laneHeaders', { children: '.lane-card', duration: 520, ease: 'out(3)' }),
  createLayout('#laneMatrix', { children: '.matrix-cell', duration: 520, ease: 'out(3)' }),
  createLayout('#laneNumbers', { children: '.lane-number', duration: 520, ease: 'out(3)' }),
];

function expandLane(selectedLane) {
  layouts.forEach((layout) => {
    layout.update(() => applyGridWeights(selectedLane), {
      duration: 620,
      ease: 'out(4)',
      playbackEase: 'out(2)',
      swapAt: { scale: [0.985, 1], opacity: [0.72, 1] },
    });
  });
}

function applyGridWeights(selectedLane) {
  const columns = Array.from({ length: 8 }, (_, i) =>
    i + 1 === selectedLane ? 'minmax(0, 1.9fr)' : 'minmax(0, .72fr)'
  ).join(' ');
  for (const id of ['laneHeaders', 'laneMatrix', 'laneNumbers']) {
    document.getElementById(id).style.gridTemplateColumns = columns;
  }
}
```

## Pitfalls

- Do not use animation as decoration only. The expansion must reveal or prioritize useful information.
- Do not let the animation library take over layout permanently; CSS grid/flex should still define the stable states.
- Do not trust a visual glance alone. Measure computed columns/child widths after animation.
- Blank or opaque browser-tool exceptions after animation are not enough to declare failure if the page is usable, console messages are clean, and measured layout state is correct; still report the caveat honestly.
