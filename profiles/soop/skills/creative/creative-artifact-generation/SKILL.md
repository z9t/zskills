---
name: creative-artifact-generation
description: "Class-level generation of visual, interactive, diagrammatic, ASCII, video, and design artifacts."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [creative, design, diagrams, html, svg, ascii, p5js, manim, excalidraw, touchdesigner]
---

# Creative Artifact Generation

Use this umbrella for one-off creative artifacts: architecture diagrams, hand-drawn diagrams, ASCII art/video, infographics, HTML design mockups, DESIGN.md tokens, p5.js sketches, Manim videos, Pretext demos, TouchDesigner control, and web-design-system inspired pages.

## Shared workflow

1. Clarify medium only when it changes the tool choice; otherwise choose the best fit.
2. Produce an actual artifact file or generated media, not just a description.
3. Validate/render when possible: open HTML/SVG, run p5/Manim build, or inspect generated JSON.
4. Return the file path/URL and concise usage notes.

## Diagrams

- Use SVG/HTML for polished dark architecture/cloud/infra diagrams.
- Use Excalidraw JSON for hand-drawn, editable diagrams.
- Prefer labels, grouping, arrows, and visual hierarchy over dense prose.

## Web/design mockups

Use HTML/CSS artifacts for landing pages, decks, prototypes, and comparison variants. Borrow visual language from known systems (Stripe, Linear, Vercel, etc.) while making the result specific to the user's brief. Validate that the HTML opens without missing assets.

## Generative and interactive sketches

Use p5.js for interactive/generative art and shaders; include controls when helpful. Use Pretext for quick browser demos with modern component aesthetics.

## Video and animation

Use Manim for math/algorithm explanations; use ASCII video pipelines for stylized video output. Render a preview and report real command output or blockers.

## Infographics and comics

For Baoyu-style educational visuals, pick a layout/style/palette deliberately and keep type/style/palette consistent across panels.

## Token/design specifications

For DESIGN.md, validate against the expected token spec and provide export/use instructions.

## Pitfalls

- Do not stop at a prompt; create or render the artifact.
- Keep generated assets together under a clear output directory.
- For editable formats, preserve source files as well as exported previews.
