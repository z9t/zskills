# Deck Bench live-mode skinny-cell session notes

This reference captures a reusable debugging pattern from a Deck Bench/SwarmDeck live-mode session. It is not a task log; it is the compact lesson bank for future anime.js smart-grid work.

## Situation

The user was viewing the Deck Bench UI on iPad and reported that expanded cells still looked the same height. The implementation changes were being tested on a local browser URL, but the user was likely on a different route: a config/index “live feedback” page rather than the fullscreen `live-mode.html` page.

Durable lesson: before tuning visuals, identify the exact route and loaded asset query strings on the device the user is looking at.

## Route/asset checks

Useful checks:

```js
(() => ({
  href: location.href,
  js: [...document.scripts].map(s => s.src).filter(Boolean),
  css: [...document.styleSheets].map(s => s.href).filter(Boolean),
}))()
```

For Deck Bench specifically, distinguish:

- `/deckbench/index` or `/deck-bench/index.html` — config bench with live feedback/preview; not the fullscreen anime.js live-mode page.
- `/deckbench/live-mode.html` or `/deck-bench/live-mode.html` — fullscreen live-mode page.
- On iPad, use the Mac LAN IP, not `127.0.0.1`.

When the server has aliases, verify each alias returns the same asset refs:

```sh
for path in /deckbench/live-mode.html /deck-bench/live-mode.html /deckbench/live-view; do
  curl -s "http://127.0.0.1:PORT$path" | grep -o 'live-mode\\.css[^" ]*\\|live-mode\\.js[^" ]*'
done
```

## Anime.js v4 pattern

Use anime.js for the actual choreography, not just the presence of a library import.

Recommended shape:

```js
import { animate, createLayout, stagger } from "/deck-bench/vendor/animejs-4.4.1.esm.min.js";

const layouts = [
  createLayout("#laneMatrix", { children: ".matrix-cell", duration: 520, ease: "out(3)" }),
];

function runSmartLayout(targetLane, expanded) {
  layouts.forEach((layout) => {
    layout.update(() => applyLaneWeights(targetLane, expanded), {
      duration: 620,
      ease: "out(4)",
      playbackEase: "out(2)",
    });
  });
}
```

Pitfall found: do not pass unverified custom objects to anime.js v4 `swapAt`; an invalid `swapAt` option caused click-time runtime errors. Keep layout options simple unless verified against the installed anime.js build.

## Making cells truly skinny/swallowed

Spanning an expanded cell is not enough. The grid tracks must be reweighted.

Example row weighting:

```js
const rows = Array.from({ length: 8 }, (_, idx) => {
  const row = idx + 1;
  if (footprint) {
    return row >= footprint.row && row < footprint.row + footprint.rowSpan
      ? "minmax(0, 3.15fr)"
      : "minmax(0, .18fr)";
  }
  return "minmax(0, 1fr)";
});
```

Then clamp non-expanded cells so side cells inside fat rows do not remain tall pillars:

```css
.lane-matrix.smart-expanded .matrix-cell:not(.cell-expanded) {
  align-self: center;
  height: 50%;
  min-height: 6px;
  padding-block: 0;
  border-radius: 999px;
}

.matrix-cell.cell-covered {
  opacity: 0 !important;
  visibility: hidden;
  transform: scale(.5) !important;
  pointer-events: none;
}
```

## Browser verification probes

After clicking the target cell/group, verify interaction-time behavior, not only syntax.

```js
window.__deckBenchErrors = [];
window.onerror = (m, src, line, col, err) => {
  window.__deckBenchErrors.push({ m: String(m), src, line, col, err: String(err?.stack || err || "") });
};
window.onunhandledrejection = (e) => {
  window.__deckBenchErrors.push({ m: "rejection", err: String(e.reason?.stack || e.reason || "") });
};
```

Measurement probe:

```js
(() => new Promise(resolve => setTimeout(() => {
  const h = id => Math.round(document.getElementById(id).getBoundingClientRect().height);
  const ex = document.querySelector('.cell-expanded');
  resolve({
    expanded: Math.round(ex.getBoundingClientRect().height),
    topCell: h('cell-57'),
    sideCell: h('cell-5'),
    bottomCell: h('cell-49'),
    covered: document.querySelectorAll('.cell-covered').length,
    errors: window.__deckBenchErrors || [],
    rows: getComputedStyle(document.getElementById('laneMatrix')).gridTemplateRows,
  });
}, 1200)))()
```

Good outcome in the session: expanded terminal became hundreds of pixels tall while surrounding rails measured in single/double-digit pixel heights, covered cells were hidden, and no click-time JS errors remained.

## Communication lesson

If the user says the visual result does not match, suspect URL/device/asset mismatch before further tuning. Give the exact URL and asset versions under test. Avoid carrying unrelated session phrases into the explanation; keep the conversation on the current surface unless the user asks otherwise.
