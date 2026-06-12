---
name: control-surface-ui
description: Design and implement compact companion UIs for physical control surfaces, live dashboards, and grid-based operator panels. Use when building iPad/browser companion displays for MIDI controllers, decks, lane grids, live-mode panels, or any UI where small physical channels need richer state than hardware can show.
---

# Control Surface Companion UI

Use this skill when a browser/iPad display acts as the soft face of a physical controller: APC/Launchpad-style grids, Deck Bench lane displays, live-mode dashboards, agent lanes, channel monitors, or any screen that must align with physical hardware while showing state the hardware cannot.

The goal is not to make a web page with many words. The goal is to make an instrument panel: glanceable, aligned, compact, and alive.

## Core principles

1. Physical geometry first
   - Match the physical control surface before decorating.
   - If the hardware has 8 lanes, the companion screen should use the same 8-column rhythm.
   - Keep headers, grid cells, and footers on the same column template so they do not drift.
   - Verify with an actual screenshot/camera view when possible.

2. Text belongs where the eye has room
   - Small lane boxes should not carry repeated prose.
   - Put detailed text in a selected/output panel.
   - Put repeated/global context once in the mode/header area.
   - Avoid repeating the same noun in adjacent places: `Lane 1 · lane 1 · lane 1` is waste.

3. Compact labels beat clipped labels
   - Prefer `L1`, `L2`, or just `1` over `Lane 1` when columns are narrow.
   - Prefer icon + compact state over full state phrases.
   - Examples:
     - `○ idle`
     - `● ready`
     - `◇ todo`
     - `◌ wait`
     - `▲ block`
     - `✓ done`
   - If text is routinely truncated, redesign the information hierarchy instead of shrinking forever.

4. Icons carry repeated category; text carries exception
   - If every lane is in `animation mode`, do not print `animation mode` eight times.
   - Define the mode once in the mode panel.
   - Use a small icon, color, or state chip on each lane.
   - Let only the active/problem lane show a short need phrase.

5. Selected panel is the explanation layer
   - Lane cards are for scanning.
   - Selected output is for explanation, logs, terminal snippets, and high-level needs.
   - Keep selected output dense: smaller monospace type, tight line height, low padding, no repeated boilerplate.
   - Use compact summaries before raw logs when screen height is limited.

6. Prefer honest viewport behavior over fake fullscreen
   - On iPad Safari, arbitrary `requestFullscreen()` is unreliable or unsupported for normal pages.
   - Do not depend on a fullscreen button as the only way to hide browser chrome.
   - Provide real scroll room so the user can swipe upward slightly and let Safari collapse its tabs/address bar.
   - A sticky live panel plus extra scroll space below usually works better than programmatic scroll tricks.

7. Animate structure, not decoration
   - Use animation to preserve spatial continuity when expanding a lane or changing state.
   - Surrounding lanes should resize/adapt smoothly rather than jump.
   - The animation should clarify where information moved, not distract from the operator task.

8. Use tiny motion glyphs as a state language
   - For very dense companion UIs, unicode/braille spinners can communicate “alive”, “scanning”, “handoff”, “blocked”, or “thinking” without adding prose.
   - Keep spinner selection in config (`stateDefaults`, `modeDefaults`, `statusIntent`) rather than hard-coding it in component logic.
   - Good defaults: `breathe` for idle, `orbit` for waiting/thinking, `pulse` for ready/handoff, `checkerboard` for blocked, `scanline` for hard-blocked/validation, `fillsweep` for complete/refresh.
   - Vendor a browser/global build when the panel must work offline or without npm at display time.
   - Do not overuse motion: one small glyph beside a lane/profile identity is enough.

## Recommended anime.js v4 pattern

Use anime.js v4 for adaptive grid/lane transitions when a selected lane expands and other lanes shrink.

Typical browser import for vendored v4:

```js
import { animate, createLayout, stagger } from "/deck-bench/vendor/animejs-4.4.1.esm.min.js";
```

Create separate layouts for separate grid containers if headers, matrix, and footers need to remain column-aligned:

```js
const layouts = [
  createLayout("#laneHeaders", { children: ".lane-card", duration: 520, ease: "out(3)" }),
  createLayout("#laneMatrix", { children: ".matrix-cell", duration: 520, ease: "out(3)" }),
  createLayout("#laneNumbers", { children: ".lane-number", duration: 520, ease: "out(3)" }),
];
```

When a lane expands, update the shared CSS grid-template-columns for every lane-aligned container:

```js
function applyLaneWeights(selectedLane, expanded) {
  const columns = Array.from({ length: 8 }, (_, i) => {
    if (!expanded) return "minmax(0, 1fr)";
    return i + 1 === selectedLane ? "minmax(0, 1.9fr)" : "minmax(0, .72fr)";
  }).join(" ");

  for (const id of ["laneHeaders", "laneMatrix", "laneNumbers"]) {
    document.getElementById(id).style.gridTemplateColumns = columns;
  }
}
```

Then let anime.js layout transitions wrap the structural change:

```js
layouts.forEach((layout) => {
  layout.update(() => applyLaneWeights(targetLane, expanded), {
    duration: 620,
    ease: "out(4)",
    playbackEase: "out(2)",
  });
});
```

Pitfall: do not pass arbitrary animation-property objects such as `swapAt: { scale: [...], opacity: [...] }` unless the installed anime.js v4 build documents that shape. In Deck Bench this produced an interaction-time `TypeError: s.match is not a function` inside anime.js. Keep `createLayout()`/`layout.update()` focused on FLIP/layout movement, and add separate `animate()` calls for selected-cell pulse, terminal reveal, swallowed-cell fade, and surrounding-cell stagger.

Use staggered cell pulses sparingly to show continuity:

```js
animate(".matrix-cell", {
  scale: [0.985, 1],
  delay: stagger(5, { grid: [8, 8], from: selectedCellIndex }),
  duration: 360,
  ease: "out(3)",
});
```

## Fullscreen 64-cell board pattern

When a physical 8×8 surface is the core interaction, let the 64 cells own the viewport. Keep mode-h lane triggers as compact rails above/below the matrix, and move explanatory text into a small HUD or selected-output layer. For Deck Bench-style tasks, individual cells and lane groups should expand into nearby empty grid cells for terminal logs, screenshots, and test images, instead of opening a dead modal over the board.

Implementation notes:

- Use `position: fixed; inset: 0; height: 100dvh; width: 100vw` for true board-first live mode when the user asks for all-screen cells.
- Keep `#laneHeaders`, `#laneMatrix`, and `#laneNumbers` on the same 8-column rhythm.
- For cell expansion, search neighboring cells for a footprint such as `4×3`, `3×3`, `4×2`, `3×2`, `2×2`, then fall back to `1×1`.
- Default to using empty cells, but when the user asks for a selected/active cell group to become the main output surface, let that selected cell push/cover neighboring cells and become the terminal/image window instead of staying a tiny colored cell.
- Bottom-row cells need a calculated footprint start row/column; do not set `row 8 / span 3`, which spills outside the grid. Anchor the expanded cell at the footprint's start cell, not always at the selected note's visual row.
- Use anime.js v4 `createLayout()` around grid-template changes so the selected cell/group expands and surrounding cells sort/scale smoothly.
- When the user wants cells to “swallow vertically,” do not stop at `grid-row: span N`; also reweight `grid-template-rows` so footprint rows become visibly taller and surrounding rows compress. Verify with bounding-box sizes.
- If compressed cells still look too tall, turn surrounding cells into skinny rails/pills: reduce compressed row weights aggressively, center non-expanded cells with `align-self: center`, clamp their height around 50%, hide secondary text, and keep the expanded terminal/image surface dominant.
- Bind lane rails and matrix-cell clicks separately. Matrix cells also carry lane metadata, so a generic `[data-lane]` click handler can overwrite selected-cell state with lane-group state.
- Expanded content should render image-looking fields (`image`, `imageUrl`, `screenshot`) as images and logs/summaries as escaped terminal text.
- Cache-bust ESM script URLs while iterating in Safari/browser live views.

See `references/deck-bench-64-cell-smart-expansion.md` for the detailed implementation and verification pattern.

## Compact lane text recipe

For each lane card:

- Primary: compact lane/agent label (`L1`, `Build`, `QA`, `soop`)
- Secondary: icon + compact state (`● ready`, `○ idle`)
- Tertiary: only active/problem lane gets a short need phrase

When lanes represent Hermes/iTerm/model profiles, create a separate identity palette instead of hard-coding names into the lane UI. Each profile should have a stable `id`, short label, color, icon kind (`emoji`, `material`, `svg`), icon value, provider/model hint, and optional iTerm profile mapping. Use the palette to render lane identity by color/icon/short label so the lane card can stay terse.

Profile identity matching pitfalls:

- Prefer exact matches on `id`, label, short label, or iTerm profile.
- Only allow loose substring matches for longer identifiers, not 1–2 letter short labels.
- A short label like `AN` must not accidentally match common words like `lane` or every lane becomes the same identity.
- Treat official company SVG logos as replaceable assets; use generated badges or initials until the actual SVG asset pack is present.

Avoid:

- `Lane 1 LANE 1 · READY_HANDOFF animation mode enter focus...`
- Printing the same mode/action phrase in every lane
- Letting every card show clipped text

Prefer:

- `L1`
- `● ready`
- `blank settle 2/2` only on the active lane

## iPad Safari browser chrome pattern

If the user wants to run in Safari on iPad rather than switching browser/PWA:

1. Keep the app usable in normal Safari.
2. Add extra scroll room below the live panel, not above it.
3. Make the live panel sticky at `top: 0`.
4. Let the user swipe upward slightly to collapse tabs/address bar.
5. Treat `requestFullscreen()` as an optional enhancement only.

Example CSS:

```css
body {
  overflow-x: hidden;
  overflow-y: auto;
}
.live-shell {
  position: sticky;
  top: 0;
  min-height: 100dvh;
}
.browser-chrome-spacer {
  height: 96px;
  pointer-events: none;
}
```

Place `.browser-chrome-spacer` after the live shell so it creates scroll room without pushing the UI down at first paint.

## Verification checklist

- Page loads with no console errors.
- Syntax checks pass (`node --check` for JS).
- Eight lane headers, grid columns, and lane footers share the same measured column widths.
- Active lane expansion changes measured widths rather than merely changing color.
- No repeated long phrases appear in every lane card.
- No lane card’s primary state depends on clipped text to be understood.
- On iPad/Safari workflows, user can manually scroll a little to collapse browser chrome.
- Screenshot/camera evidence confirms the display aligns with the physical controller.

## Pitfalls

- Do not trust desktop browser fullscreen behavior to predict iPad Safari.
- Do not solve clipped text only by reducing font size; usually the information hierarchy is wrong.
- Do not let the HUD/header grow until it steals the board's visual hierarchy. Keep headings compact and ellipsized; the 64-cell surface should dominate.
- Do not import unrelated project names or context when discussing a control-surface task. If the user says a phrase belongs to another conversation, acknowledge once, stop repeating it, and keep the implementation/report scoped to the current surface.
- Do not put logs/terminal prose in all lane cards. Put it in selected output, or when the selected cell/group expands, move it into that expanded cell surface.
- Do not let animation obscure hardware alignment; headers, cells, and footers must move together.
- Do not make a companion display decorative. It should answer: current mode, selected lane, state, attention/need, and what changed.

## References

- `references/deck-bench-live-mode-compaction.md` — session notes from building Deck Bench live-mode: anime.js v4 layout, iPad Safari scroll-room workaround, and compact lane labeling.
- `references/profile-identity-palette.md` — profile/iTerm/model identity palette pattern: color/icon/provider fields, compact lane rendering, and safe short-label matching pitfall.
- `references/unicode-animation-glyph-language.md` — unicode-animations spinner catalog/config pattern for using braille glyph motion as compact state/mode/profile language.