# Working Menu Bar SVGs from DNSdish

These simplified single-path SVGs render cleanly as template images
at 22×18px. Each was created to replace complex 512×512 Pixelmator SVGs
that rendered as blobs when `isTemplate = true`.

## Dish antenna (left-looking) — normal state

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

## Dish antenna (right-looking) — thinking/updating state

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 18">
  <ellipse cx="8" cy="7" rx="8" ry="4" fill="none" stroke="#000" stroke-width="1.5"/>
  <path d="M0 7 Q0 13 8 13 Q16 13 16 7" fill="none" stroke="#000" stroke-width="1.5"/>
  <line x1="8" y1="0" x2="8" y2="3" stroke="#000" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="3" y1="0" x2="13" y2="0" stroke="#000" stroke-width="2" stroke-linecap="round"/>
  <line x1="8" y1="11" x2="8" y2="16" stroke="#000" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M9 14 A5 5 0 0 0 12 14" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M10 11 A7 7 0 0 0 13 11" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M11 8 A9 9 0 0 0 14 8" fill="none" stroke="#000" stroke-width="1"/>
</svg>
```

## Finger pointing up — error/attention state

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 18">
  <rect x="2" y="11" width="8" height="6" rx="2" fill="none" stroke="#000" stroke-width="1.2"/>
  <rect x="4" y="0" width="4" height="12" rx="2" fill="none" stroke="#000" stroke-width="1.2"/>
  <circle cx="6" cy="2" r="2" fill="#000"/>
</svg>
```

## What made these work vs the originals

- **viewBox matches target size** (20×18, not 512×512)
- **Single color** (`stroke="#000" fill="#000"`) — template mode flattens everything to foreground color
- **No opacity tricks** — no `opacity="0"`, `visibility="hidden"`, or layered groups
- **Thin strokes** (1–2px) at the actual display scale
- **No complex fills** — simpler shapes read better at tiny sizes
