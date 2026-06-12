---
name: creative-visual-artifacts
description: "Use when producing visual artifacts with code or structured prompts: UI mockups, web design systems, diagrams, DESIGN.md files, p5.js sketches, Pretext demos, Excalidraw, and HTML/SVG architecture visuals."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [creative, design, diagrams, html, svg, p5js, excalidraw]
    related_skills: []
---

# Creative Visual Artifacts

## Overview

Use this umbrella for visual outputs that are authored as code or structured files: HTML/CSS mockups, design systems, UI sketches, SVG architecture diagrams, Excalidraw diagrams, p5.js sketches, and Pretext text-layout demos. Pick the output format by how the user will view, edit, or reuse the artifact.

## When to Use

- User asks for a UI mockup, landing page, design direction, or visual comparison.
- User asks for architecture, flow, sequence, or concept diagrams.
- User asks for a DESIGN.md design-token file.
- User asks for p5.js/generative/interactive browser art.
- User asks for Excalidraw-editable diagrams.
- User asks to emulate a known product design language.

## Format Selection

| Need | Format |
|---|---|
| Fast visual UI variants | disposable HTML/CSS mockups |
| Shippable-looking single-page artifact | HTML with inline CSS/JS |
| Architecture/cloud/system diagram | HTML + inline SVG or Excalidraw |
| Hand-drawn editable diagram | `.excalidraw` JSON |
| Design tokens for coding agents | `DESIGN.md` |
| Interactive/generative art | p5.js sketch |
| Text measurement/layout demos | Pretext + HTML canvas/DOM |

## Workflow

1. Clarify only if audience/output format is ambiguous.
2. Produce a real file, not just a description.
3. Use a coherent palette, spacing scale, typography, and component system.
4. Verify by opening/rendering/screenshotting when tools allow.
5. Return the path and describe how to view/edit it.

## UI Design and Mockups

For design work, start from context rather than vibes: audience, surface, content hierarchy, tone, constraints, and desired action. Generate 2-3 variants when the user is exploring; generate one polished artifact when they already chose a direction.

Use real-world design systems as inspiration, but do not copy logos or proprietary assets. Translate patterns into original HTML/CSS.

## Architecture and Excalidraw Diagrams

- HTML/SVG is best for polished static diagrams.
- Excalidraw JSON is best when the user wants hand-editable diagrams.
- Use semantic color mapping: compute, storage, network, users, risks.
- Label edges and data/control flows; avoid unlabeled spaghetti.

## DESIGN.md

Use DESIGN.md when the user wants a portable design identity for future agents. Include YAML frontmatter tokens plus markdown rationale. Validate contrast and token consistency where possible.

## p5.js and Pretext

Use p5.js for canvas art, visualizations, animation, interaction, shaders, and audio-reactive visuals. Use Pretext when accurate multiline text measurement/layout is the main challenge.

## Common Pitfalls

1. **Only describing a design.** Create a real file.
2. **Mixing too many styles.** Choose one visual language and apply it consistently.
3. **Wrong artifact type.** Editable diagrams should be Excalidraw; polished diagrams can be SVG/HTML.
4. **Ignoring viewport/responsiveness.** Test common screen sizes when relevant.
5. **Broken external dependencies.** Prefer self-contained files unless the user requests a framework.

## Verification Checklist

- [ ] Output format matches the user's editing/viewing needs.
- [ ] File exists and can be opened/rendered.
- [ ] Visual hierarchy, spacing, color, and typography are coherent.
- [ ] Any generated code is self-contained or dependencies are documented.
- [ ] User receives path plus viewing/editing instructions.
