# Profile identity palette for control-surface UIs

Session-derived pattern for Deck Bench / Hermes / iTerm lanes.

## Problem

Small lane cards become unreadable if they repeat full profile names, mode names, and model/provider text. The operator needs to recognize who/what owns a lane at a glance without reading clipped prose.

## Pattern

Add a separate profile identity config and render lanes from it:

```json
{
  "profiles": [
    {
      "id": "animator",
      "kind": "hermes",
      "label": "Animator",
      "shortLabel": "AN",
      "color": "#27e4d6",
      "iconKind": "emoji",
      "icon": "🪽",
      "provider": "openai",
      "model": "gpt-5.5",
      "itermProfile": "animator",
      "notes": "Short identity for Deck Bench lanes."
    }
  ],
  "providers": {
    "openai": { "label": "OpenAI", "badge": "O", "color": "#19c37d" },
    "anthropic": { "label": "Anthropic", "badge": "A", "color": "#d89b62" }
  }
}
```

Expose this as its own editor/palette page or panel with fields for:

- profile id
- display label
- short label
- kind: `hermes`, `iterm`, `model`, `human`
- color
- icon kind: `emoji`, `material`, `svg`
- icon/material/SVG asset name
- provider
- model
- iTerm profile name
- notes

## Rendering rule

Lane cards should use:

- identity color as lane accent
- identity icon or provider badge as the visual anchor
- short label as the text label
- compact state below it
- short need phrase only for active/problem lane

Fallback for unknown identities: `L1`, `L2`, etc. Do not repeat `Lane 1` in multiple regions.

## Matching pitfall

Do not use unrestricted substring matching on short labels. A short label like `AN` matches the word `lane`; this made every lane render as Animator in Deck Bench. Safer matching:

1. exact match on id/label/shortLabel/iTerm profile
2. loose substring match only for longer identifiers, e.g. length >= 4
3. fallback to lane number when uncertain

## Asset guidance

Provider/company logos can be added later as SVG assets. Until the SVG pack is available, use neutral generated badges/initials. Avoid claiming that generated initials are official logos.
