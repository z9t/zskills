# Auth-Dish Design Relay — Full Worked Example (17 Rounds)

Complete 17-round autonomous design relay from the 2026-05-25 session. Three profiles iterated a macOS credential app UI with zero human involvement after seeding.

## Profiles

| Profile | Model | Role |
|---------|-------|------|
| designer | kimi-k2.5 (kimi-coding) | Excalidraw wireframes, design decisions |
| swiftui | gpt-5.5 (openai-codex) | Native SwiftUI implementation |
| animator | grok-4.20 (xai) | Animation/transition polish |

## Evolution by Round

| 1 | Foundation | 102-element wireframe, 3 icon concepts, popover layout |
| 2 | Feedback integration | Motion spec added, cross-pollination starts |
| 3 | Vertical wizard + drill-in | Settings panel, matchedGeometry detail view |
| 4 | Button polish | matchedGeometry, transitions tightened |
| 5 | NSStatusItem | Keyboard navigation, haptics proposed |
| 6 | Production details | Error states, shimmer, accessibility guards |
| 7 | Edge states | Locked overlay, retry banners, toast queue |
| 8 | Footer + export | 4-icon footer, NSSavePanel, keyboard shortcuts |
| 9 | Material Symbols Rounded chosen | Usage/Quota view, provider billing models |
| 10 | 5-icon footer | Quota states, locale-aware currency |
| 11 | @Observable architecture | Production metrics/palette/motion system |
| 12 | Implementation refactor | Design system components extracted |
| 13 | Provider logos | SVG fallback, cache manifest, logo resolution |
| 14 | Production design system | Row variants, billing display |
| 15 | Animator polish | Staggered billing reveals, logo animations |
| 16 | Final spec | Cache priority, failure states, tooltips, localization, haptics |
| 17 | Final polish | Toast choreography, interactiveSpring, reduceMotion everywhere |

## Key Discoveries

### Bar direction encodes billing model

- **Monthly quota**: bar FILLS UP as tokens consumed → red at top (consumption visual)
- **Prepaid credit**: bar EMPTIES DOWN as spent → red at bottom (depletion visual)
- The bar direction tells you the billing type without reading labels

### Provider logos: Lobe Icons

`/Users/max/Documents/projects/Design/assets/lobe-icons/packages/static-svg/icons/` — 850 SVGs, every AI provider. Three variants: plain (template-mode, light/dark), `-color` (full color), `-text` (with name). Supersedes older ai_logos directory.

### Late constraints need a round to absorb

Design briefs seeded mid-pipeline sit in backlog. Team switched from SF Symbols to Material Symbols Rounded at round 9, integrated Lobe Icons SVGs from round 14.

### Cron dispatch requires creating profile's gateway

Cron jobs created under seek (with `profile: designer`) only dispatch when seek's gateway runs.

### Cross-pollination natural

By round 2, swiftui integrated animator's motion spec before animator ran — because the designer's wireframe included the spec from previous output.

## Cost

~8 hours autonomous, 17 rounds, 80 Pidge messages, ~$15-20 in API calls across three models.
