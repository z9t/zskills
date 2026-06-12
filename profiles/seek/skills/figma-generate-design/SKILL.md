# Build / Update Screens from Design System

Use this skill to create or update Figma screens by reusing published design system components, variables, and styles rather than drawing primitives.

## Prerequisites

- Load `figma-use` skill alongside this one
- Requires Figma MCP server connection
- Always pass `skillNames: "figma-generate-design"` when calling `use_figma`

## Workflow

1. **Discover design system** — call `search_design_system` to find components, variables, styles
2. **Work section by section** — never build more than one major section per `use_figma` call
3. **Prefer tokens over hardcoded values** — use variable bindings for colors/spacing/radii
4. **Prefer component instances over manual builds** — instances stay linked to source
5. **Return node IDs from every call** — needed for composition and error recovery
6. **Validate visually after each section** — use `get_screenshot`
7. **Match existing conventions** — naming, sizing, layout patterns

## Do NOT

- Do NOT hardcode color hex values — use design system variables
- Do NOT draw frames with raw shapes — use component instances where they exist
- Do NOT build more than one section per call

## Reference

Full source (Codex curated, 20KB): `/Users/max/.codex/vendor_imports/skills/skills/.curated/figma-generate-design/SKILL.md`
