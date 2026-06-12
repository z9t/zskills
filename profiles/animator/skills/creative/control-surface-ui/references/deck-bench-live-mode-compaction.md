# Deck Bench live-mode compaction notes

Session context: Deck Bench/SwarmDeck live-mode companion display for an APC mini mk2-like 8-lane controller, viewed on iPad Safari and aligned by Continuity Camera.

## What worked

- Create a separate fullscreen-ish live-mode page rather than using the editor page.
- Build the screen around physical lane geometry: 8 equal lane columns, header cards above, 8×8 matrix below, lane number footer below that.
- Use anime.js v4 `createLayout` to animate lane expansion/adaptive scaling rather than snapping grid widths.
- Use shared `grid-template-columns` across lane headers, matrix, and footer so expansion stays aligned.
- Use separate `createLayout` instances for separate containers (`#laneHeaders`, `#laneMatrix`, `#laneNumbers`). A single large parent layout can fail to preserve the expected column measurement/animation semantics.

## iPad Safari finding

The user wanted to keep using Safari on iPad, not switch browsers or require a PWA workaround. Buttons for fullscreen/hiding browser chrome were not reliable:

- `requestFullscreen()` is not reliable/available for ordinary pages on iPad Safari.
- Programmatic scroll may not collapse the tab/address UI reliably.
- Manual user scroll is the robust path.

Useful pattern:

```html
<main class="live-shell">...</main>
<div class="browser-chrome-spacer" aria-hidden="true"></div>
```

```css
body { overflow-x: hidden; overflow-y: auto; }
.live-shell { position: sticky; top: 0; min-height: 100dvh; }
.browser-chrome-spacer { height: 96px; pointer-events: none; }
```

Put the spacer after the live shell. This gives Safari real scroll room without pushing the UI down. The user can swipe upward slightly and the live layout stays pinned while browser chrome collapses.

## Text compaction correction

Initial lane cards repeated too much:

- `Lane 1` appeared multiple times.
- `animation mode enter focus` appeared in every lane.
- Long state strings like `ready_handoff` and phrases were clipped.

User correction: move to *less* of a text-based environment. Use compact labels/icons. Avoid text that is guaranteed to be cut off.

Better lane card shape:

```text
L1
● ready
blank settle 2/2   # active/problem lane only
```

Inactive lane:

```text
L2
○ idle
```

Footer row:

```text
1 2 3 4 5 6 7 8
```

Selected panel can contain compact detail:

```text
mode: Deck-bench guide/editor
L1  agent: L1  state: ready
need: blank settle 2/2
```

## State icon map used

```js
const stateIcons = {
  empty: "○",
  unworked: "◇",
  soft_waiting: "◌",
  blocked: "▲",
  hard_blocked: "▲",
  complete: "✓",
  ready_handoff: "●",
};
```

Compact state names:

```js
const stateLabels = {
  empty: "idle",
  unworked: "todo",
  soft_waiting: "wait",
  blocked: "block",
  hard_blocked: "BLOCK",
  complete: "done",
  ready_handoff: "ready",
};
```

## Verification signals

Good browser snapshot after compaction looked like:

- Selected heading: `L1`
- Lane cards: `L1 ● READY blank settle 2/2`, `L2 ○ IDLE`, ...
- Footer: `1 2 3 4 5 6 7 8`
- No console JS errors
- `node --check deck-bench/live-mode.js` passed

## General lesson

For live control surfaces, if labels are clipped everywhere, the answer is usually not smaller text. The answer is a better visual language: number, icon, color, and selected-detail panel.