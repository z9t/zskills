# Hermes Dashboard Skinning

The web dashboard (`hermes dashboard`, `http://127.0.0.1:9119`) can be themed and extended without modifying the codebase.

## Quick Theme

Drop a YAML file in `~/.hermes/dashboard-themes/`:

```yaml
name: soop
label: SOOP
description: Austere warm browns

palette:
  background:
    hex: "#1a1410"
    alpha: 1.0
  midground:
    hex: "#c4a882"
    alpha: 1.0
  warmGlow: "rgba(218, 165, 32, 0.10)"
  noiseOpacity: 0.35

typography:
  fontSans: "Inter, system-ui, sans-serif"
  fontMono: "JetBrains Mono, monospace"
  baseSize: "14px"

layout:
  radius: "0"
  density: compact

customCSS: |
  /* Hide admin tabs user won't need */
  nav a[href="/analytics"],
  nav a[href="/config"],
  nav a[href="/env"] {
    display: none !important;
  }
```

Select from the palette icon in the dashboard header. The theme applies live.

## Dashboard Plugin (Custom Tab)

A JS bundle + manifest that adds a tab, replaces a page, or adds UI slots.

**Structure:**
```
~/.hermes/plugins/<name>/dashboard/
├── manifest.json
└── dist/
    ├── index.js       # IIFE, uses window.__HERMES_PLUGIN_SDK__
    └── style.css      # optional
```

**manifest.json:**
```json
{
  "name": "soop-dashboard",
  "label": "SOOP",
  "icon": "Eye",
  "version": "1.0.0",
  "tab": {
    "path": "/soop",
    "override": "/"
  },
  "entry": "dist/index.js"
}
```

**index.js (minimal):**
```javascript
(function () {
  var SDK = window.__HERMES_PLUGIN_SDK__;
  var React = SDK.React;
  var Card = SDK.components.Card;
  var CardContent = SDK.components.CardContent;

  function MyPage() {
    return React.createElement(Card, null,
      React.createElement(CardContent, null,
        React.createElement("p", null, "Custom dashboard tab")
      )
    );
  }

  window.__HERMES_PLUGINS__.register("soop-dashboard", MyPage);
})();
```

## Key SDK Components

Available on `window.__HERMES_PLUGIN_SDK__`:
- `React` — the React instance (don't import directly)
- `hooks` — useState, useEffect, useCallback, useMemo, useRef
- `components` — Card, CardHeader, CardTitle, CardContent, Badge, Button, Input, Label

Tab icons use Lucide names: Activity, BarChart3, Clock, Code, Database, Eye, FileText, Globe, KeyRound, MessageSquare, Package, Puzzle, Settings, Shield, Sparkles, Star, Terminal, Wrench, Zap.

## Hiding Built-in Tabs

Use `customCSS` in the theme to hide unwanted nav links:

```css
nav a[href="/analytics"],
nav a[href="/config"],
nav a[href="/env"],
nav a[href="/docs"] { display: none !important; }
```

Built-in tab paths: `/` (chat), `/sessions`, `/analytics`, `/models`, `/logs`, `/cron`, `/skills`, `/plugins`, `/profiles`, `/config`, `/env` (keys), `/docs`.

## Backend API

Plugins can expose FastAPI routes via `dashboard/plugin_api.py`. Routes mount at `/api/plugins/<name>/`. The JS bundle calls them with `fetch()`.

## Reference

Full docs: https://hermes-agent.nousresearch.com/docs/user-guide/features/extending-the-dashboard
Local copy: `/Users/max/know/max_knowall/Hermes reference/hermes-agent/website/docs/user-guide/features/extending-the-dashboard.md`
