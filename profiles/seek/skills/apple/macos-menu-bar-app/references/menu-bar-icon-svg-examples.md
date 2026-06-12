# Menu Bar Icon SVG Examples

## ✅ Correct: Simplified single-path template SVG

These render cleanly as `isTemplate = true` at 22×18:

### Dish antenna (left-facing)
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 18">
  <ellipse cx="12" cy="7" rx="8" ry="4" fill="none" stroke="#000" stroke-width="1.5"/>
  <path d="M4 7 Q4 13 12 13 Q20 13 20 7" fill="none" stroke="#000" stroke-width="1.5"/>
  <line x1="12" y1="0" x2="12" y2="3" stroke="#000" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="7" y1="0" x2="17" y2="0" stroke="#000" stroke-width="2" stroke-linecap="round"/>
  <line x1="12" y1="11" x2="12" y2="16" stroke="#000" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M8 14 A5 5 0 0 1 11 14" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M7 11 A7 7 0 0 1 10 11" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M6 8 A9 9 0 0 1 9 8" fill="none" stroke="#000" stroke-width="1"/>
</svg>
```

### Finger pointing up (error/attention state)
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 18">
  <rect x="2" y="11" width="8" height="6" rx="2" fill="none" stroke="#000" stroke-width="1.2"/>
  <rect x="4" y="0" width="4" height="12" rx="2" fill="none" stroke="#000" stroke-width="1.2"/>
  <circle cx="6" cy="2" r="2" fill="#000"/>
</svg>
```

## ❌ Wrong: Complex multi-path SVGs from design tools

Pixelmator Pro exports have 97+ paths with strokes, fills, opacity, visibility,
and multiple color values. These produce unrecognisable blobs when scaled to
22×18 and rendered as templates.

Example of what to avoid:
```xml
<svg width="512" height="512" viewBox="0 0 512 512">
  <g id="NewLayer2">
    <path fill="none" stroke="#171612" stroke-width="26.48" opacity="0" visibility="hidden" .../>
    <!-- 96 more paths with varied stroke/fill/opacity -->
  </g>
</svg>
```

## Design Rules for Menu Bar SVGs

- viewBox must match the display size exactly (22×18 or 20×18)
- Single color: `#000` for fills and strokes
- No opacity, no visibility toggles
- No `<g>` groups with transforms
- `fill="none"` with `stroke="#000"` for outlines; `fill="#000"` for solid shapes
- `stroke-width` between 1.0 and 2.0
- Test by setting `isTemplate = true` — the entire image should be a clean silhouette
