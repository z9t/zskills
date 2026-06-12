# Dashboard Theming Examples

Working examples built this session. Drop into `~/.hermes/dashboard-themes/`.

## SOOP Theme (`soop.yaml`)

Austere warm browns. Compact, zero radius. Hides admin tabs only.

```yaml
name: soop
label: SOOP
description: Austere warm browns — practical, not flashy

palette:
  background: { hex: "#1a1410", alpha: 1.0 }
  midground: { hex: "#c4a882", alpha: 1.0 }
  foreground: { hex: "#daa520", alpha: 0.25 }
  warmGlow: "rgba(218, 165, 32, 0.10)"
  noiseOpacity: 0.35

typography:
  fontSans: "Inter, system-ui, -apple-system, sans-serif"
  fontMono: "JetBrains Mono, ui-monospace, SF Mono, monospace"
  baseSize: "14px"
  lineHeight: "1.5"
  letterSpacing: "-0.01em"

layout:
  radius: "0"
  density: compact

componentStyles:
  card:
    boxShadow: "inset 0 0 0 1px rgba(196, 168, 130, 0.12)"
    background: "rgba(26, 20, 16, 0.85)"
  header:
    background: "rgba(26, 20, 16, 0.95)"

colorOverrides:
  primary: "#daa520"
  primaryForeground: "#1a1410"
  ring: "#daa520"
  border: "rgba(196, 168, 130, 0.15)"
  muted: "rgba(196, 168, 130, 0.08)"
  destructive: "#cd5c5c"
  success: "#6b8e23"

customCSS: |
  nav a[href="/analytics"],
  nav a[href="/models"],
  nav a[href="/config"],
  nav a[href="/env"],
  nav a[href="/docs"] { display: none !important; }
  .card { padding: 0.75rem !important; }
```

## SOOP Dashboard Plugin

Overrides the home page with Kanban board + status + quick actions.

**manifest.json:**
```json
{
  "name": "soop-dashboard",
  "label": "SOOP",
  "icon": "Eye",
  "version": "1.0.0",
  "tab": {
    "path": "/soop",
    "position": "after:chat",
    "override": "/"
  },
  "entry": "dist/index.js"
}
```

**dist/index.js** — Uses Plugin SDK. React + shadcn components available
via `window.__HERMES_PLUGIN_SDK__`. Fetches `/api/status` for battery/temp,
`/api/kanban/board` for Kanban columns. Renders KanbanGrid component with
column counts + top 5 tasks per column. Quick action buttons for common
tasks (network scan, email check, music, system health).

Full source at `~/.hermes/plugins/soop-dashboard/dashboard/dist/index.js`
and in `~/Code/dad-homeops/dashboard/soop-plugin/`.

## Plugin Discovery

Plugins at `~/.hermes/plugins/<name>/dashboard/` are auto-discovered
on dashboard load. No restart needed. Refresh the browser to pick up
new plugins.

Theme files at `~/.hermes/dashboard-themes/<name>.yaml` are also
auto-discovered. Switch from the palette icon in the header.
