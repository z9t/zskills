---
name: hermes-dashboard
description: Skin and extend the Hermes web dashboard with themes and plugins — YAML palette, custom CSS, JS plugins, page overrides, Kanban views
version: 1.0.0
category: devops
metadata:
  hermes:
    tags: [hermes, dashboard, themes, plugins, skinning, web-ui]
---

# Hermes Dashboard — Skinning & Extending

How to reskin the Hermes web dashboard (`hermes dashboard` at `:9119`) and
build plugins that override pages or add custom tabs.

## When to Use

- Building a custom dashboard theme for a profile (SOOP, Dennis, etc.)
- Hiding tabs the user won't need
- Replacing the home page with a custom view (Kanban board, status dashboard)
- Adding custom tabs with React components via the Plugin SDK
- Setting background images, logos, custom fonts, or component-level styling

## Quick Theme

Drop a YAML file in `~/.hermes/dashboard-themes/`:

```yaml
name: mytheme
label: My Theme
description: Custom dashboard theme

palette:
  background:
    hex: "#1a1410"
    alpha: 1.0
  midground:
    hex: "#c4a882"
    alpha: 1.0
  foreground:
    hex: "#daa520"
    alpha: 0.25
  warmGlow: "rgba(218, 165, 32, 0.10)"
  noiseOpacity: 0.35

typography:
  fontSans: "Inter, system-ui, sans-serif"
  fontMono: "JetBrains Mono, ui-monospace, monospace"
  baseSize: "14px"
  lineHeight: "1.5"

layout:
  radius: "0"
  density: compact

componentStyles:
  card:
    boxShadow: "inset 0 0 0 1px rgba(196, 168, 130, 0.12)"

customCSS: |
  /* Hide tabs selectively */
  nav a[href="/analytics"],
  nav a[href="/config"] {
    display: none !important;
  }
```

Refresh the dashboard. Pick the theme from the palette icon in the header.
Selection persists to `config.yaml` under `dashboard.theme`.

## Full Theme YAML Reference

Every key is optional — missing values fall back to the built-in `default` theme.

### Palette (3-layer color cascade)

The dashboard derives every shadcn token (card, popover, muted, border, primary,
ring, etc.) from this triplet via CSS `color-mix()`.

| Key | Description |
|-----|-------------|
| `palette.background` | Deepest canvas color. Drives page bg and card fill. |
| `palette.midground` | Primary text/accent color. |
| `palette.foreground` | Top-layer highlight. Default is white at alpha 0. |
| `palette.warmGlow` | `rgba(...)` vignette color. |
| `palette.noiseOpacity` | 0–1.2 grain multiplier. |

Each layer: `{hex: "#RRGGBB", alpha: 0.0–1.0}` or bare hex string.

### Typography

| Key | Type | Description |
|-----|------|-------------|
| `fontSans` | string | Body copy font-family |
| `fontMono` | string | Code font-family |
| `fontDisplay` | string | Heading font (falls back to fontSans) |
| `fontUrl` | string | External stylesheet URL for web fonts |
| `baseSize` | string | Root font size (e.g. `"14px"`) |
| `lineHeight` | string | Default line height |
| `letterSpacing` | string | Default letter spacing |

### Layout

| Key | Values | Description |
|-----|--------|-------------|
| `radius` | CSS length | Corner radius (`"0"`, `"0.5rem"`, etc.) |
| `density` | `compact` / `comfortable` / `spacious` | Spacing multiplier |

### Layout Variant

```yaml
layoutVariant: standard   # standard | cockpit (sidebar rail) | tiled (full-width)
```

### Assets — Background Images & Logos

Ship artwork URLs. Each becomes a CSS var (`--theme-asset-<name>`).
The `bg` slot auto-wires into the dashboard backdrop.

```yaml
assets:
  bg: "https://example.com/hero-bg.jpg"    # auto-wired into backdrop
  logo: "/my-images/logo.png"              # header branding
  hero: "/my-images/hero.png"
  crest: "/my-images/crest.svg"
  header: "/my-images/header-art.png"
  custom:
    scanLines: "/my-images/scanlines.png"  # → --theme-asset-custom-scanLines
```

Values: bare URLs (auto-wrapped in `url()`), pre-wrapped CSS functions, or `"none"`.
Each also emits `--theme-asset-<name>-raw` (bare URL for `<img src>`).

### Component Chrome Overrides

Per-component styling without CSS selectors. Supported buckets: `card`, `header`,
`footer`, `sidebar`, `tab`, `progress`, `badge`, `backdrop`, `page`.

```yaml
componentStyles:
  card:
    boxShadow: "inset 0 0 0 1px rgba(64, 200, 255, 0.28)"
    background: "linear-gradient(180deg, rgba(10,22,52,0.85), rgba(5,9,26,0.92))"
    clipPath: "polygon(12px 0, 100% 0, 100% calc(100% - 12px), calc(100% - 12px) 100%, 0 100%, 0 12px)"
  header:
    background: "linear-gradient(180deg, rgba(16,32,72,0.95), rgba(5,9,26,0.9))"
  tab:
    clipPath: "polygon(6px 0, 100% 0, calc(100% - 6px) 100%, 0 100%)"
```

Properties use camelCase (emitted as kebab). Values are plain CSS strings.

### Color Overrides

Override specific shadcn tokens the palette derivation can't produce:

```yaml
colorOverrides:
  primary: "#ffce3a"
  primaryForeground: "#05091a"
  accent: "#3fd3ff"
  ring: "#3fd3ff"
  destructive: "#ff3a5e"
  border: "rgba(64, 200, 255, 0.28)"
```

Supported: `card`, `cardForeground`, `popover`, `popoverForeground`, `primary`,
`primaryForeground`, `secondary`, `secondaryForeground`, `muted`, `mutedForeground`,
`accent`, `accentForeground`, `destructive`, `destructiveForeground`, `success`,
`warning`, `border`, `input`, `ring`.

## Setting Themes via CLI

```bash
hermes -p <profile> config set dashboard.theme <theme-name>
```

## Hiding Tabs

The dashboard doesn't have a native "hide tab" feature. Use `customCSS` in
the theme to hide specific tabs:

```css
nav a[href="/analytics"],
nav a[href="/models"],
nav a[href="/config"],
nav a[href="/env"],
nav a[href="/docs"] { display: none !important; }
```

**Built-in tab paths:** `/`, `/chat`, `/sessions`, `/analytics`, `/models`,
`/logs`, `/cron`, `/skills`, `/plugins`, `/profiles`, `/config`, `/env`, `/docs`.

**Pitfall:** Don't hide too aggressively. Users may want Logs, Cron, Skills,
and Profiles. Hide only admin/config tabs they really won't use. Err on the
side of keeping things visible.

## Dashboard Plugins

Plugins live at `~/.hermes/plugins/<name>/dashboard/` with this structure:

```
dashboard/
├── manifest.json    # required — tab config, icon, entry point
├── dist/
│   ├── index.js     # required — pre-built JS bundle (IIFE)
│   └── style.css    # optional — custom CSS
└── plugin_api.py    # optional — backend API routes (FastAPI)
```

### manifest.json

```json
{
  "name": "my-plugin",
  "label": "My Plugin",
  "icon": "Eye",
  "version": "1.0.0",
  "tab": {
    "path": "/my-plugin",
    "position": "after:skills",
    "override": "/"
  },
  "entry": "dist/index.js"
}
```

**Key fields:**
- `tab.path` — URL path for the tab
- `tab.position` — `"end"`, `"after:<path>"`, or `"before:<path>"`
- `tab.override` — set to a built-in route (e.g. `"/"`) to REPLACE that page
- `tab.hidden` — when true, register component without adding a tab (slot-only plugins)

### JS Bundle (IIFE)

Uses `window.__HERMES_PLUGIN_SDK__` for React and components. No build step.

```javascript
(function () {
  "use strict";
  var SDK = window.__HERMES_PLUGIN_SDK__;
  if (!SDK) return;
  var React = SDK.React;
  var useState = SDK.hooks.useState;
  var useEffect = SDK.hooks.useEffect;
  var Card = SDK.components.Card;
  var CardContent = SDK.components.CardContent;
  var Badge = SDK.components.Badge;

  function MyPage() {
    return React.createElement(Card, null,
      React.createElement(CardContent, null,
        React.createElement("p", null, "Hello from custom tab.")
      )
    );
  }

  window.__HERMES_PLUGINS__.register("my-plugin", MyPage);
})();
```

**Available SDK components:** Card, CardHeader, CardTitle, CardContent, Badge,
Button, Input, Label (+ more shadcn/ui primitives).

**Available hooks:** useState, useEffect, useCallback, useMemo, useRef,
useContext, createContext.

## Page Override Pattern

To replace the home page with a custom dashboard:

1. Set `tab.override: "/"` in manifest.json
2. Build a component that fetches data from Hermes API endpoints
3. Register via `window.__HERMES_PLUGINS__.register("name", Component)`

The `/api/status` and `/api/kanban/board` endpoints are available for
fetching live data from within plugins.

## Profile-Specific Skins

Store theme + plugin with the profile for distribution:

```
~/Code/my-profile/
├── dashboard/
│   ├── soop-theme.yaml       # copy to ~/.hermes/dashboard-themes/
│   └── soop-plugin/          # copy to ~/.hermes/plugins/<name>/dashboard/
│       ├── manifest.json
│       └── dist/index.js
└── README.md                 # install instructions
```

Theme is selected via `dashboard.theme: soop` in the profile's `config.yaml`.

### Setting Themes via CLI

Themes can also be set per-profile from the command line without editing YAML:

```bash
# Set a theme for a specific profile
hermes -p <profile> config set dashboard.theme <theme-name>

# Verify
hermes -p <profile> config show | grep dashboard
```

**Known working built-in themes** (confirmed via `hermes config set`):
- `poseidon` — deep blue ocean theme
- `rose` — warm rose/pink theme

Other built-in theme names can be discovered by trying `hermes config set dashboard.theme <name>` — if accepted without error, the theme exists (either built-in or as a YAML file in `~/.hermes/dashboard-themes/`).

### Bulk Color-Coding Profiles

Script at `~/.hermes/scripts/colour-profiles` generates unique dashboard theme YAMLs for every profile based on macOS folder labels (FinderInfo) and sets `dashboard.theme` in each profile's `config.yaml`. Profiles with the same folder label get spread-apart colors in the same family. Unlabeled profiles fill the remaining color wheel gaps.

```bash
python3 ~/.hermes/scripts/colour-profiles
```

Creates per-profile YAML files in `~/.hermes/dashboard-themes/` and runs `hermes -p <name> config set dashboard.theme <name>` for each.

## Pitfalls

- **Theme changes need dashboard refresh.** Switch themes from the header
  icon or set `dashboard.theme` in config.yaml.
- **Plugins need dashboard restart.** New plugins require a dashboard
  reload (refresh the browser page).
- **customCSS is capped at 32 KiB per theme.**
- **Icon names are Lucide icons.** Unknown names fall back to `Puzzle`.
- **Don't hide too many tabs.** Keep Logs, Cron, Skills, Plugins, Profiles,
  and Sessions visible.
- **React.createElement only.** JSX needs a bundler (esbuild, Vite, rollup).
  Plain IIFE with `React.createElement` works without any build step.

## iTerm Tab Color Integration

iTerm2 profiles can be color-matched to Hermes dashboard themes using **Dynamic Profiles** — JSON files in `~/Library/Application Support/iTerm2/DynamicProfiles/`. iTerm2 auto-detects new files on launch.

### Creating a Dynamic Profile

```json
{
  "Profiles": [{
    "Name": "scout",
    "Guid": "hermes-scout",
    "Tab Color": {
      "Red Component": 0.15,
      "Green Component": 0.68,
      "Blue Component": 0.38,
      "Alpha Component": 1.0,
      "Color Space": "sRGB"
    },
    "Badge Text": "🔍",
    "Tags": ["hermes"],
    "Custom Directory": "Recycle"
  }]
}
```

- `Tab Color` uses 0–1 RGB components (not 0–255 hex).
- `Badge Text` appears in the top-right corner — emoji-only is cleaner.
- `Tags` group profiles in iTerm's profile selector.
- `Custom Directory: "Recycle"` means each new tab/window starts in the user's home directory.

### Bulk Generation

Script at `~/.hermes/scripts/colour-profiles` generates matching dashboard theme YAMLs AND iTerm dynamic profiles for every Hermes profile. Colors are spread across the wheel, respecting existing macOS folder labels.

### Deploying to Remote Machines

SCP the JSON files to the target's `~/Library/Application Support/iTerm2/DynamicProfiles/`. No AppleScript needed — iTerm2 picks them up on next launch.
