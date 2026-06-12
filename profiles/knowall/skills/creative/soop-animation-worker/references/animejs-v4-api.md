# anime.js v4 Confirmed API (via esm.sh)

Verified 2026-05-05 using animejs@4.4.1 via esm.sh.

## Working imports

```js
import { animate, createLayout, stagger } from 'https://esm.sh/animejs@4';
```

All three are named exports from the esm.sh bundle. The bundle also exports:
`createTimeline`, `createDraggable`, `createScope`, `createSpring`, `createTimer`,
`createAnimatable`, `createMotionPath`, `createDrawable`, `splitText`, `scrambleText`,
`morphTo` (SVG), `shuffle`, `random`, `randomPick`, `clamp`, `lerp`, `mapRange`,
`spring`, `easings`, `eases`, `onScroll`, `scrollContainers`, `waapi`, and more.

## stagger() — use option

```js
// Reliable: function form
stagger(35, { use: (el, i) => i })

// Possibly unreliable: string form for dataset attributes
stagger(35, { use: 'data-index' })  // may not resolve el.dataset.index
```

The string `'data-index'` is passed to `getOriginalAnimatableValue(target, 'data-index')`
which looks up animatable DOM properties — dataset attributes may not be registered there.
The function form `(el, i) => i` is always safe.

## createLayout() — element reordering

`createLayout(container)` returns an AutoLayout instance.

```js
const layout = createLayout(stage);
layout.update(() => {
  // Mutate DOM here — reorder children, change CSS classes, etc.
  sorted.forEach(el => stage.appendChild(el));
}, {
  duration: 900,
  delay: stagger(35, { use: (el, i) => i }),
  ease: 'outQuart',
});
```

`update()` snapshots rects → runs callback → animates delta.
Returns synchronously; animations run internally.

## animate() — single element

```js
const inst = animate(el, {
  opacity: [0, 1],
  scale: [0.5, 1],
  duration: 400,
  ease: 'outBack',
});
// inst is thenable — await for completion
await inst;
```

## Easing strings (v4 format)

Valid: `outQuart`, `inOutQuad`, `outExpo`, `outBack`, `inQuart`, `inOutBack`, `outCubic`, `inCubic`, `out(2)`, `inOut(3)` etc.

NOT v3-style: `easeOutQuart`, `easeInOutQuad`.
