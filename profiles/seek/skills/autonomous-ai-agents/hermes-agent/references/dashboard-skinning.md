# Dashboard Skinning — Themes & Plugins

How to reskin the Hermes web dashboard for a specific user or use case.
Covers both themes (YAML) and plugins (JavaScript bundles).

## Themes

Themes are YAML files at `~/.hermes/dashboard-themes/<name>.yaml`. Every field
is optional — missing keys fall back to the built-in `default` theme. Select
from the palette icon in the dashboard header.

### Minimal theme (2 colors)
```yaml
name: neon
label: Neon
palette:
  background: "#000000"
  midground: "#ff00ff"
```

### Full theme (all knobs)
```yaml
name: mytheme
label: My Theme
palette:
  background: {hex: "#1a1410", alpha: 1.0}
  midground: {hex: "#c4a882", alpha: 1.0}
  foreground: {hex: "#daa520", alpha: 0.25}
  warmGlow: "rgba(218,165,32,0.10)"
  noiseOpacity: 0.35
typography:
  fontSans: "Inter, system-ui, sans-serif"
  fontMono: "JetBrains Mono, monospace"
  baseSize: "14px"
  lineHeight: "1.5"
layout:
  radius: "0"
  density: compact
layoutVariant: standard        # standard | cockpit | tiled
componentStyles:
  card:
    boxShadow: "inset 0 0 0 1px rgba(196,168,130,0.12)"
colorOverrides:
  primary: "#daa520"
  ring: "#daa520"
  border: "rgba(196,168,130,0.15)"
customCSS: |
  /* Hide admin tabs the user won't need */
  nav a[href="/analytics"],
  nav a[href="/config"],
  nav a[href="/env"] {
    display: none !important;
  }
```

### Hiding tabs via customCSS
A theme can hide built-in dashboard tabs with CSS selectors:
```
nav a[href="/analytics"]    # Analytics
nav a[href="/models"]       # Models
nav a[href="/logs"]         # Logs
nav a[href="/cron"]         # Cron
nav a[href="/skills"]       # Skills
nav a[href="/plugins"]      # Plugins
nav a[href="/profiles"]     # Profiles
nav a[href="/config"]       # Config
nav a[href="/env"]          # Keys
nav a[href="/docs"]         # API Docs
```

Only hide tabs the user genuinely won't use. Be conservative — removing too
much frustrates users who later need those features.

## Plugins

Plugins extend the dashboard with custom tabs, page overrides, or UI slots.
Directory: `~/.hermes/plugins/<name>/dashboard/`

### manifest.json
```json
{
  "name": "my-plugin",
  "label": "My Plugin",
  "icon": "Sparkles",
  "version": "1.0.0",
  "tab": {
    "path": "/my-plugin",
    "position": "after:skills",
    "override": "/"
  },
  "entry": "dist/index.js"
}
```

### index.js (IIFE bundle)
```javascript
(function () {
  "use strict";
  var SDK = window.__HERMES_PLUGIN_SDK__;
  if (!SDK) return;
  var React = SDK.React;
  var Card = SDK.components.Card;
  var CardContent = SDK.components.CardContent;

  function MyPage() {
    return React.createElement(Card, null,
      React.createElement(CardContent, null,
        React.createElement("p", null, "Hello from my plugin.")
      )
    );
  }
  window.__HERMES_PLUGINS__.register("my-plugin", MyPage);
})();
```

### tab.override
Set `"override": "/"` to replace the home page. Set to another built-in path
(`/sessions`, `/config`, etc.) to replace that page.

### Available SDK components
`Card`, `CardHeader`, `CardTitle`, `CardContent`, `Badge`, `Button`, `Input`, `Label`

### Available SDK hooks
`useState`, `useEffect`, `useCallback`, `useMemo`, `useRef`, `useContext`, `createContext`

## Pitfalls
- CSS selectors for tab hiding are fragile — they match exact href paths. If the
  dashboard changes URL structure, tabs may reappear.
- Plugins need no build step — plain IIFE JavaScript. Use `React.createElement`,
  not JSX, unless you pre-bundle with esbuild/Vite.
- Plugin discovery is cached — restart the dashboard (or refresh the page) to
  pick up new plugins.
- `tab.override` replaces the entire page. If you want to augment instead of
  replace, use page-scoped slots instead.
