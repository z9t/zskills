# SOOP Animation Worker Notes

## Project anchors

Multiple copies may exist on the SMB mount, commonly provider-suffixed paths such as:

```text
/Volumes/Z9T-HUB._smb._tcp.local/Documents/soop.work_minimax/landingpage/
/Volumes/Z9T-HUB._smb._tcp.local/Documents/soop.work_deepseek/landingpage/
```

Verify which workspace the dev server is serving:

```bash
lsof -p $(lsof -ti :8765) | grep cwd
```

Restart on the correct workspace:

```bash
kill $(lsof -ti :8765)
cd /Volumes/Z9T-HUB._smb._tcp.local/Documents/soop.work_minimax/landingpage
python3 -m http.server 8765
```

Framework files:

```text
framework/block.js         # Block primitive variants
framework/compositions.js  # grid, wall, hierarchy, mosaic
framework/transitions.js   # FLIP helpers such as morphTo
framework/layouts.js       # named presets
BRIEF.md                   # design system and brand language
index.html                 # shipped holding page
```

## Brand system

SOOP is an agentic supervisor company. Hierarchy: Super Doop (allocator) → Dept Soop (interprets/dishes tasks) → Worker Boop (works).

Primitive: flat coloured block. With text it reads as tape-label/highlighter stamp; without text it reads as a redaction bar.

Palette from original sessions: warm brown `#2E1A06` background and butter yellow `#F6E14A` foreground. Type: Fraunces, weight 600, optical size 144, soft 100, tight letter spacing.

Tone: dry, deadpan, slightly Australian. Lowercase is acceptable. Avoid cartoon mascot, blobs, or generic SaaS gradients.

## anime.js v4 confirmed patterns

Import:

```js
import { animate, createLayout, stagger } from 'https://esm.sh/animejs@4';
```

Use `createLayout` for same-element sorting/reordering. Use function-form stagger:

```js
delay: stagger(35, { use: (el, i) => i })
```

`morphTo`-style helpers that clear and rebuild DOM do not preserve element identity, so they fade/scale rather than true FLIP-travel. This is fine for scene replacement; not for sorting.

## Good SOOP narratives

- Classified brief: redacted document unredacts then forms hierarchy.
- Block cascade: DOOP emits SOOP blocks, SOOP blocks emit BOOP blocks.
- Wall reorganization: equal block wall reflows around a larger allocator block.

Avoid fade-in hero text, feature-card carousels, or zany particle effects.

## Debugging

- Add a transparent fixed error overlay that becomes visible on JS errors.
- `curl` local files and CDN imports before debugging logic.
- If the page appears stale, check server root first.
- Layout update calls may return synchronously while animation continues; wait duration + buffer between scenes.
