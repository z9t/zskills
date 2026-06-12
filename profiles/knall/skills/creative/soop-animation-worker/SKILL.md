---
name: soop-animation-worker
description: Build SOOP landing pages using anime.js v4 and the SOOP block framework. Create animation-first pages where block movement explains the product — blocks arrive, sort, and cycle through tagline layouts. Use when building, iterating, or debugging SOOP animation work.
---

# SOOP Animation Worker

Build animation-first SOOP landing pages using the SOOP block framework and anime.js v4. The animation *is* the explainer — blocks arriving, sorting, and rearranging communicates the product without static text or hero banners.

## Anchors

```sh
# Source folders — multiple copies may exist on the SMB mount
/Volumes/Z9T-HUB._smb._tcp.local/Documents/soop.work_minimax/landingpage/
/Volumes/Z9T-HUB._smb._tcp.local/Documents/soop.work_deepseek/landingpage/
# Named by provider suffix (_minimax, _deepseek, _claude, etc.)

# Framework (pure ESM, no build step)
landingpage/framework/block.js         # Block primitive — 4 variants
landingpage/framework/compositions.js  # Layout builders — grid, wall, hierarchy, mosaic
landingpage/framework/transitions.js   # FLIP helpers — morphTo, redactOut, unredactIn
landingpage/framework/layouts.js       # Named presets — the-wall-org, the-mosaic, etc.

# Dev server — only one per port, kill/re-root between workspace switches
cd <landingpage> && python3 -m http.server 8765
# Serves at http://127.0.0.1:8765/

# Check which workspace the server is actually serving
lsof -p $(lsof -ti :8765) | grep cwd

# Kill and restart on the correct workspace
kill $(lsof -ti :8765)
cd /Volumes/Z9T-HUB._smb._tcp.local/Documents/soop.work_minimax/landingpage
python3 -m http.server 8765 &

# Verify: curl -s http://127.0.0.1:8765/ | head -3 (should show DOCTYPE html, not Error)
# Verify all assets: scripts/verify-assets.sh

# Design brief
landingpage/BRIEF.md     # Full design system, brand language, future direction
landingpage/index.html   # The shipped holding page (edit this, or create new)
```

## Design System Primer

SOOP is an agentic supervisor company. The brand was born from voice-to-text mishearing "supervisor".

**Hierarchy:** Super Doop (chief allocator) → Dept Soop (interprets, dishes tasks) → Worker Boop (works)

**Primitive:** The flat coloured block. Two readings:
- With text → tape-label / highlighter stamp
- Without text → redaction bar (declassified-document aesthetic)

**Variants:** `tape` (bg=fg, text=bg), `redaction` (bg=fg, no text), `inverse-tape` (bg=bg, text=fg, bordered), `negative-redact` (bg=bg, no text, bordered)

**Palette:** `--bg: #2E1A06` (warm brown), `--fg: #F6E14A` (butter yellow). Colour is flexible per the brief, but concept and motion matter more.

**Type:** Fraunces, weight 600, opsz 144, SOFT 100, letter-spacing -0.025em, line-height 1.04

**Tone:** Dry, deadpan, slightly Australian. Lowercase. No cartoon mascot, no blobs/orbs/gradient filler. Restrained, not zany.

## anime.js v4 Confirmed Patterns

Import from esm.sh (confirmed working, v4.4.1):

```js
import { animate, createLayout, stagger } from 'https://esm.sh/animejs@4';
```

### createLayout — sorting/reordering animation

The core mechanic for SOOP: blocks that physically rearrange themselves. Use when blocks need to sort by role, priority, or index within the same container (DOM stays, order changes).

```js
const layout = createLayout(stage);

// Reorder children by data-role
const sorted = [...stage.children].sort((a, b) => {
  const order = { doop: 0, soop: 1, boop: 2 };
  return (order[a.dataset.role] ?? 99) - (order[b.dataset.role] ?? 99);
});

layout.update(() => {
  sorted.forEach(el => stage.appendChild(el));  // appendChild moves existing elements
}, {
  duration: 900,
  delay: stagger(35, { use: (el, i) => i }),  // function form is reliable
  ease: 'outQuart',
});
```

**Pitfall:** `{ use: 'data-index' }` as a string may not resolve dataset attributes — prefer the function form `{ use: (el, i) => i }` which passes `(element, position, total)`.

**After createLayout:** the animations are internally managed; `update()` returns synchronously. Add a `sleep(duration + buffer)` before the next scene to let the FLIP animation complete.

### animate — individual element animations

```js
await animate(el, {
  opacity: [0, 1],
  scale: [0.5, 1],
  duration: 400,
  delay: i * 60,
  ease: 'outBack',
});
// animate() returns a thenable — await resolves on completion
```

### morphTo — full layout replacement (from transitions.js)

Use when the entire composition changes (new elements, different structure). Snapshot → swap DOM → animate delta.

```js
import { morphTo } from './framework/transitions.js';

await morphTo(stage, () => scaleHierarchy({ doop: 'DOOP', soops: [...], boops: [...] }), {
  duration: 800,
  stagger: 20,
});
```

**Critical pitfall — morphTo does NOT reuse DOM elements:** `morphTo()` clears `innerHTML` and appends the builder's new DocumentFragment. This means every call creates *entirely new elements*. The FLIP algorithm finds zero element-identity matches (old elements are removed, new ones are fresh), so ALL blocks fade in (opacity 0→1 + scale 0.7→1) instead of travelling. The result looks like a smooth composition-to-composition fade transition — not a true block-by-block FLIP. For same-element sorting, use `createLayout` instead. When using `morphTo` between compositions (redaction → wall-org → org-chart), this fade-in behaviour is acceptable and still reads as deliberate.

### Choosing createLayout vs morphTo

- **createLayout:** same elements, just reordering/sorting — DOM stays, positions change
- **morphTo:** different elements/composition — old DOM replaced, new elements fly in

## Block Framework Quick Reference

```js
import { createBlock, tape, redaction, inverseTape, setVariant, setText } from './framework/block.js';

// Create
const el = createBlock({ text: 'DOOP', variant: 'tape', size: 'massive', data: { role: 'doop' } });
const bars = redaction({ size: 'mid', width: '240px' });
const label = inverseTape('dev.', { size: 'large' });

// Compositions (each returns a DocumentFragment ready to append)
import { evenGrid, brickWall, wordTiles, scaleHierarchy, letterMosaic, redactedDocument, wallBand, wallWithGiant, brickWallByRole } from './framework/compositions.js';

// Named presets (wrappers around compositions with SOOP defaults)
import { LAYOUTS } from './framework/layouts.js';
// LAYOUTS: the-wall-equal, the-wall-org, the-wall-parts, the-wall-band, 
//          the-stamp, the-org-chart, the-mosaic, the-redaction, the-grid
```

## Building a Landing Page — Recipe

1. **Read BRIEF.md** first — understand the brand, palette, tone, and what shipped
2. **Start dev server** on :8765 from the landingpage directory
3. **Pick one clear idea** — don't try to do all the brief's sketches at once. One narrative arc: blocks arrive messy → sort into hierarchy → cycle taglines
4. **Phase 1: Arrival** — create blocks with `data-role` and `data-index`, render in scrambled order, stagger them in with `animate()` opacity/scale
5. **Phase 2: Sort** — use `createLayout.update()` to reorder by role. This is the core explainer — the animation itself shows DOOP→SOOP→BOOP hierarchy
6. **Phase 3+: Cycle** — use `morphTo` between named compositions (`scaleHierarchy`, `wordTiles`, `letterMosaic`, `redactedDocument`) with tagline stamps
7. **Respect `prefers-reduced-motion`** — show a static org chart when the user prefers reduced motion
8. **Provide a fallback** — wrap the animation sequence in try/catch with a plain text fallback

## Animation Narrative Examples

Good approaches that explain SOOP through motion:
- **Classified Brief:** redacted document → unredact to reveal words → FLIP into org chart
- **Block Cascade:** massive DOOP appears → emits Soop blocks → Soops emit Boop blocks → Boops travel and "complete"
- **Wall Reorganization:** brick wall of equal blocks → Doop block grows massive → wall reflows around it

Bad approaches (avoid):
- Fade-in hero text with a CTA button (not animation-first)
- Carousel of feature cards (generic SaaS)
- Zany particle effects or rainbow gradients (off-brand)

## References

- `references/animejs-v4-api.md` — Confirmed working imports, stagger options, createLayout behavior, easing strings.
- `references/error-overlay.md` — Transparent debug overlay pattern for diagnosing JS errors without browser DevTools access.

## Scripts

- `scripts/verify-assets.sh` — Check all framework files and CDN imports return 200. Run after starting the dev server.

## Known Issues

- **esm.sh availability:** anime.js v4 CDN import requires internet access. Test `curl -s https://esm.sh/animejs@4 | head -5` if imports fail.
- **Stagger `use` option:** string form `{ use: 'data-index' }` may not resolve HTMLElement.dataset — use function form `{ use: (el, i) => i }` for reliability.
- **createLayout timing:** `update()` returns synchronously but animations run async. Add `sleep(duration + 300ms)` before triggering the next scene transition.
- **Multiple createLayout calls:** each call snapshots current positions. If elements are mid-animation from a previous update, positions may be wrong. Complete or cancel prior animations first.
- **Path mismatch:** the project may be at `soop.work/`, `soop.work_deepseek/`, `soop.work_minimax/`, etc. — always verify the actual SMB mount path before starting the dev server. Diagnostic: `lsof -p $(lsof -ti :8765) | grep cwd` shows the server's working directory. If it's the wrong workspace, kill and restart on the correct one. ESM imports resolve relative to the server root — wrong workspace = stale JS served, pages load but with old code.
- **morphTo fades, doesn't FLIP:** When compositions create entirely new DOM elements, all blocks fade in (opacity + scale) instead of travelling from their previous positions. This is the expected behaviour — use `createLayout` for true same-element reordering.
- **Error overlay for debugging:** Include a transparent fixed `<div>` at page bottom that turns visible on JS errors. Without browser console access (SSH sessions), this is the fastest way to diagnose runtime failures.
