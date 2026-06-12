---
name: animejs-interactive-grids
description: "Build and debug anime.js v4 smart-grid interfaces: expanding cells, FLIP layout transitions, iPad live views, and spatial control surfaces."
---

# Anime.js Interactive Grids

Use this skill when building or debugging grid-based browser interfaces where cells expand, collapse, swallow surrounding space, or animate as a physical/spatial control surface. Typical examples: Deck Bench/SwarmDeck live-mode grids, APC mini mk2 8x8 surfaces, dashboard tiles, terminal panes inside cells, and adaptive smart-layout demos.

## Principles

- First identify the exact page the user is viewing. A beautiful patch on the wrong route is only a painted door.
- Treat anime.js as choreography, not decoration. If the user asks for anime.js behavior, do more than static CSS changes: use layout transitions, reveal/hide motion, sequencing, and measurable state changes.
- For Max’s Deck Bench/SwarmDeck work, stay scoped to the current surface. Do not import unrelated conversations, unrelated projects, or old session context unless the user explicitly asks for it.
- When the user is viewing on iPad, remember that `127.0.0.1` means the iPad itself. Give a LAN URL from the Mac/server host, and include cache-busting query strings when assets changed.

## Workflow

1. Confirm the actual viewed route and assets.
   - Inspect or ask for the path after the port, e.g. `/deckbench/live-mode.html`, `/deckbench/index`, `/deck-bench/live-view`.
   - Check the HTML’s loaded CSS/JS asset versions.
   - If there are route aliases, verify that all aliases serve the same HTML and same asset query strings.
   - Do not assume `index` / “live feedback” / “live view” means the same page as a fullscreen live-mode route.

2. Wire anime.js v4 explicitly.
   - Import from the local/vendor module when the project vendors anime.js:
     `import { animate, createLayout, stagger } from ".../animejs-4.x.esm.min.js";`
   - Use `createLayout(container, { children, duration, ease })` for FLIP-style layout transitions.
   - Use `layout.update(() => mutateGridState(), { duration, ease, playbackEase })` around DOM/CSS-grid state changes.
   - Avoid unverified option shapes. In this session, passing a custom object to `swapAt` in anime.js v4 caused runtime errors; remove questionable options and verify in browser.

3. Make “swallowing” measurable without making awkward fragments.
   - Change actual grid track weights, not only `grid-column`/`grid-row` spans.
   - For a selected footprint, give selected rows/columns high `fr` weights and non-selected rows/columns low `fr` weights.
   - Avoid the naive “dog tag” fix: clamping all non-expanded cells to `height: 50%; align-self: center` makes side cells float inside fat terminal rows with ugly gaps. Prefer stretching surrounding cells into deliberate rails/edge strips (`align-self: stretch; height: auto; min-height: 0`) and tune row/column weights/gaps instead.
   - Center/clamp the expansion footprint around the selected cell where possible. Pinning the selected cell to the left/top of a large footprint can leave a stray rail on one side and make the frame feel lopsided.
   - Hide covered cells decisively after animation so they do not ghost under the expanded panel.
   - Disable inherited pulse/flash animations on expanded terminal cells; otherwise opacity/filter can keep breathing after expansion and make the terminal feel unstable.

4. Choreograph the motion.
   - Use one layout update for the board reflow.
   - Add a selected-cell unfold: scale/brightness/opacity from small to full.
   - Reveal inner terminal/detail content separately with a short fade/translate.
   - Animate swallowed cells out with opacity/scale and optional directional `x`/`y` based on their relative position to the footprint.
   - Animate surrounding cells subtly so the board feels alive but not noisy.

5. Verify with real browser measurements.
   - Run syntax checks for changed JS.
   - In the browser, click the exact cell/group the user cares about.
   - Measure `getBoundingClientRect()` heights/widths for expanded cell, side cells, top/bottom cells, and covered cells.
   - Check `getComputedStyle(container).gridTemplateRows`/columns.
   - Check JS errors or unhandled rejections after the click; anime.js option mistakes often only appear at interaction time.
   - Stress-test repeated expand/collapse clicks across multiple cells. Look for leftover inline `transform`, `opacity`, `filter`, or `visibility` styles after animations settle; animation residue can scatter the grid even when CSS grid tracks are correct.
   - If using anime.js v4, use exported cleanup helpers where available (`remove`, `cleanInlineStyles`) or manually clear animated inline styles before each layout transition and after unfold animations settle.
   - If the user is on another device, report the exact URL and loaded asset versions.
   - Report the exact URL and loaded CSS/JS asset query strings. Cache-busted `?v=` strings are part of the deliverable, not trivia.

## Pitfalls

- Do not patch a local test route while the user is viewing a different route. This is the most common failure mode.
- Do not describe CSS grid changes as “anime.js” unless the transition is actually run through anime.js or paired with anime.js choreography.
- Do not stop after “it compiles.” Interaction-time errors matter more for animation code.
- Do not repeat unrelated phrases from nearby context as if they are part of the task. If the user mentions another thread only to correct scope, acknowledge briefly and return to the current surface.

## Support files

- `references/deckbench-live-mode-skinny-cells.md` records a concrete Deck Bench/SwarmDeck live-mode debugging pattern: URL alias mismatch, anime.js v4 `createLayout` usage, row/column swallowing, skinny rails, and browser verification measurements.
- `references/deckbench-live-mode-geometry.md` records the follow-up geometry correction: iPad LAN URL/port verification, avoiding centered dog-tag side cells, centering/clamping expansion footprints, and disabling inherited pulse on expanded terminal cells.