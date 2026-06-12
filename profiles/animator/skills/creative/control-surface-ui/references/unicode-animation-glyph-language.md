# Unicode animation glyph language for control surfaces

Session pattern: Deck Bench needed to become less text-heavy while still conveying state/mode/profile motion. The `unicode-animations` package gives small braille/unicode spinner frames that can act as a compact motion vocabulary.

## Spinner catalog

Useful spinner names observed from `unicode-animations`:

- `braille` — small terminal/default activity spinner
- `braillewave` — soft ambient wave
- `dna` — multi-agent/model handoff helix
- `scan` — focus/search/current lane scan
- `rain` — listening/background collection
- `scanline` — validation/readback/screen scan
- `pulse` — selected profile/lane heartbeat or handoff
- `snake` — queue traversal / route through lanes
- `sparkle` — completion flourish; use sparingly
- `cascade` — mode enter/transition
- `columns` — progress/building up
- `orbit` — thinking/in-progress
- `breathe` — idle/alive but calm
- `waverows` — many lanes updating
- `checkerboard` — conflict/blocked/compare state
- `helix` — model/reasoning stream
- `fillsweep` — refresh/reset/sync sweep
- `diagswipe` — page/table/bank transition

## Recommended config shape

Keep spinner choices in a config file instead of hard-coding UI choices:

```json
{
  "unicodeAnimations": {
    "source": "unicode-animations npm package",
    "spinners": [
      { "name": "pulse", "family": "grid", "description": "expanding pulse", "recommendedUse": "selected profile/lane heartbeat", "intervalMs": 180 }
    ],
    "stateDefaults": {
      "empty": "breathe",
      "unworked": "columns",
      "soft_waiting": "orbit",
      "blocked": "checkerboard",
      "hard_blocked": "scanline",
      "complete": "fillsweep",
      "ready_handoff": "pulse"
    },
    "modeDefaults": {
      "focus": "scan",
      "dictation": "rain",
      "roundtable": "dna",
      "bank_table_navigation": "diagswipe"
    }
  }
}
```

## Browser runtime pattern

If the UI must work without reaching npm at display time, vendor the package's browser/global build into the app, e.g.:

```html
<script src="/deck-bench/vendor/unicode-animations-braille.global.js"></script>
```

Then drive any element with `data-spinner`:

```js
function startUnicodeSpinnerLoop() {
  setInterval(() => {
    const spinners = globalThis.UnicodeAnimations?.spinners || {};
    const now = performance.now();
    document.querySelectorAll("[data-spinner]").forEach((el) => {
      const s = spinners[el.dataset.spinner];
      const target = el.querySelector(".unicode-spinner-frame");
      if (!s?.frames?.length || !target) return;
      target.textContent = s.frames[Math.floor(now / s.interval) % s.frames.length];
    });
  }, 60);
}
```

HTML:

```html
<span class="lane-motion" data-spinner="pulse" aria-hidden="true">
  <span class="unicode-spinner-frame">⠁</span>
</span>
```

## UI placement guidance

- Use glyph motion beside profile/icon identity, not as a replacement for state text.
- One small spinner per lane is enough; do not put animated glyphs in every nested cell unless the task is explicitly visual testing.
- Prefer state-driven defaults first, mode-driven defaults second.
- For selected output/state pills, a spinner before the state name works well: `⣏⠀⣹ ready_handoff`.
- Keep a catalog panel where the operator can preview all spinners and see where each is used.

## Verification checklist

- Config JSON parses.
- All `stateDefaults`/`modeDefaults` names exist in the spinner catalog.
- Browser global is present: `!!globalThis.UnicodeAnimations?.spinners`.
- Catalog panel renders all expected spinner cards.
- Live mode lane elements have `data-spinner` and changing frames.
- No console errors.
