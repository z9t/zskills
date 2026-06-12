---
name: creative-artifact-production
description: "Creative artifact umbrella: visual designs, diagrams, infographics, comics, ASCII media, sketches, animations, and browser demos."
version: 1.0.0
metadata:
  hermes:
    tags: [creative, design, diagrams, infographics, comics, ascii, animation, prototypes]
---

# Creative Artifact Production

Use this umbrella when the user asks for a visual, diagram, design mockup, comic, infographic, generative sketch, animation, or other creative artifact. The class-level workflow is: clarify the artifact type only when necessary, produce a concrete file or media output, verify it renders, and deliver the artifact path/URL.

## Decide the artifact class

- Architecture/cloud/process diagram → SVG/HTML diagram with dark theme, labeled components, arrows, and legend.
- Hand-drawn/whiteboard diagram → Excalidraw JSON or sketch-style SVG.
- Landing page, deck-style visual, product concept, or polished mock → HTML/CSS using a recognizable design system.
- Quick throwaway comparison → 2–3 HTML sketch variants.
- Infographic / knowledge comic / article illustration → structured visual narrative with consistent palette and style.
- ASCII art/video → terminal art, GIF/MP4 conversion, pyfiglet/cowsay/boxes/image-to-ascii.
- Generative art / shaders / interactive browser demo → p5.js or browser demo with local rendering verification.
- Math/algorithm animation → Manim scene rendered to video.
- Node-based/projection/audio-reactive visual → TouchDesigner or ComfyUI when configured.

## Production standards

1. Generate a real artifact file, not a description.
2. Use deterministic local tools where possible; use image/video generation backends only when the requested style requires it.
3. Keep assets self-contained or put them in a clear output folder.
4. Verify by rendering/exporting/opening the artifact or running the build command.
5. Deliver with a concise explanation and `MEDIA:`/markdown link when appropriate.

## Design and layout guidance

- Prefer strong visual hierarchy: title, key message, sections, callouts, and legends.
- Use consistent spacing, typography, stroke width, and palette.
- For HTML artifacts, keep CSS in the file unless the user requested a framework project.
- For diagrams, label edges and use simple geometry before decoration.
- For infographics/comics, separate script/story beats from layout before final rendering.

## Media-specific notes

### HTML / browser designs

Use plain HTML/CSS/JS for one-off deliverables. Verify with a browser or screenshot. Draw from proven systems (Stripe, Linear, Vercel, Apple, Notion, etc.) only as style references; do not copy protected assets.

### Diagrams

For architecture diagrams, export SVG/HTML. For hand-drawn diagrams, use Excalidraw JSON conventions and verify the JSON loads when possible.

### ASCII media

For text art, use pyfiglet/cowsay/boxes when available. For image/video-to-ASCII, generate the output and inspect a sample frame or playback metadata.

### p5.js / Manim / animation

Create the sketch or scene file, run the renderer/dev server, and verify output. For videos, report duration/resolution and path.

### Baoyu-style educational visuals

For article illustrations, comics, and infographics, keep type, style, and palette consistent across the set. Use labeled panels/sections and avoid overloading a single frame.

## Safety and scope

- Avoid copyrighted character/style mimicry unless the user owns it or asks for a broad non-infringing style.
- Do not fabricate rendered output; if rendering fails, report the blocker and fix or offer a fallback.
- Keep generated files in predictable locations so they can be reused or edited.
