---
name: animation-first-web-landing-pages
description: "Use when building, iterating, or debugging animation-led landing pages and browser demos where motion explains the product. Covers narrative block systems, anime.js v4, FLIP/reorder transitions, static fallbacks, asset verification, and brand-specific subclasses such as SOOP."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [web-animation, landing-pages, animejs, flip, browser-demo, creative-coding]
    related_skills: [claude-design, p5js, sketch]
---

# Animation-First Web Landing Pages

## Overview

Use this umbrella for browser landing pages or demos where the animation is the explanation: blocks, cards, text, or product primitives arrive, sort, transform, and recompose to communicate the product more effectively than a static hero section.

This is not generic web design. The class is **motion-led product storytelling** with robust debug/verification habits for static HTML/JS demos.

## When to Use

- Building an animation-first landing page, holding page, or product explainer.
- Iterating on a branded block/card/tile animation system.
- Debugging anime.js v4, FLIP, reorder, morph, stagger, or CDN import issues.
- Creating a static fallback for `prefers-reduced-motion`.
- Working on SOOP-style block compositions, redaction/tape-label primitives, or deadpan product motion.

Do not use this for ordinary static landing-page copy/layout work unless motion is central to the brief.

## Workflow

1. **Read the brief and existing framework first.** Identify brand primitives, palette, type, tone, and what is already shipped.
2. **Serve from the correct root.** Static ESM imports resolve relative to the dev server root; verify the server's current working directory when multiple copies exist.
3. **Pick one motion thesis.** Example: messy inputs sort into hierarchy; redactions unmask; tasks split into workers; cards become a product diagram.
4. **Define reusable primitives.** Blocks/cards/labels should be data-rich (`data-role`, `data-index`, etc.) so they can be sorted and transformed.
5. **Use same-element reordering when travel matters.** For blocks visibly moving from one layout to another, keep DOM elements and reorder them under a layout/FLIP helper.
6. **Use morph/replacement when fade-in is acceptable.** Full composition swaps with new elements usually fade/scale rather than true same-element travel.
7. **Respect reduced motion.** Provide a static diagram or low-motion state.
8. **Add browser-visible error feedback.** When DevTools access is unavailable, use a transparent overlay that becomes visible on JS errors.
9. **Verify assets and imports.** Check local framework files and CDN imports return 200 before debugging animation logic.

## anime.js v4 Patterns

Import from a known ESM CDN, then verify the URL works:

```js
import { animate, createLayout, stagger } from 'https://esm.sh/animejs@4';
```

### Individual element animation

```js
await animate(el, {
  opacity: [0, 1],
  scale: [0.5, 1],
  duration: 400,
  delay: i * 60,
  ease: 'outBack',
});
```

### Same-element sorting/reordering

Use a layout helper when the same DOM elements need to move:

```js
const layout = createLayout(stage);
const sorted = [...stage.children].sort((a, b) => order[a.dataset.role] - order[b.dataset.role]);
layout.update(() => {
  sorted.forEach(el => stage.appendChild(el));
}, {
  duration: 900,
  delay: stagger(35, { use: (el, i) => i }),
  ease: 'outQuart',
});
```

Prefer `stagger(..., { use: (el, i) => i })` over string dataset names when reliability matters.

### Composition replacement

If a helper clears `innerHTML` and creates new elements, FLIP cannot match identities. Expect a deliberate fade/scale transition, not block-by-block travel. Use this for scene changes; use same-element reordering for visible sorting.

## Labeled Subclass: SOOP Block Framework

SOOP pages use a flat coloured block as the product primitive. The brand came from a voice-to-text mishearing of “supervisor” and has a dry, deadpan, slightly Australian tone.

Hierarchy:

```text
Super Doop → Dept Soop → Worker Boop
```

Block readings:

- With text: tape-label / highlighter stamp.
- Without text: redaction bar / declassified-document aesthetic.

Common variants: `tape`, `redaction`, `inverse-tape`, `negative-redact`.

SOOP animation should explain through movement: blocks arrive messy, sort by role, form hierarchy, then cycle through product/tagline layouts. Avoid generic SaaS hero fades, zany mascot/cartoon effects, blobs, or rainbow gradient filler.

See `references/soop-animation-worker.md` for project paths, framework file names, palette/type notes, and anime.js v4 edge cases from the original SOOP sessions.

## Debug and Verification

- Start or restart the dev server from the exact workspace being edited.
- Check server root with `lsof -p $(lsof -ti :PORT) | grep cwd`.
- `curl` the page and assets to confirm the current files are served.
- Add an on-page JS error overlay for headless/remote debugging.
- Verify CDN imports separately before chasing application code.
- Test with reduced-motion settings if the animation is heavy.

## Common Pitfalls

1. **Wrong workspace served.** Multiple project copies on SMB/external mounts can make the page look stale even when files were edited correctly.
2. **Replacing DOM when travel was intended.** True FLIP/reorder needs persistent element identity.
3. **Assuming layout update is awaited.** Some layout helpers return synchronously while animations continue; add a duration buffer before the next scene.
4. **Dataset stagger selectors not resolving.** Prefer function-form `use` for stagger ordering.
5. **CDN import failure masquerading as app failure.** Verify ESM imports with `curl`.
6. **No reduced-motion fallback.** Animation-first still needs an accessible static state.

## Verification Checklist

- [ ] Brief, brand primitives, and existing framework were read.
- [ ] Dev server root matches the edited workspace.
- [ ] Assets/framework/CDN imports return successfully.
- [ ] Motion thesis is clear and not a generic hero carousel.
- [ ] Same-element reorders use persistent DOM elements.
- [ ] Full morphs are accepted as fade/scale replacements.
- [ ] Error overlay or browser console check was used.
- [ ] Reduced-motion fallback exists.
