# Hermes CLI Skin Authoring

Data-driven YAML skins for custom CLI themes. From `hermes_cli/skin_engine.py`.

## Location

- User skins: `~/.hermes/skins/<name>.yaml`
- Profile skins: `~/.hermes/profiles/<profile>/skins/<name>.yaml`

## Minimal Skin

```yaml
name: mytheme
description: A custom theme

colors:
  banner_border: "#CD7F32"
  banner_title: "#FFD700"
  banner_accent: "#FFBF00"
  banner_dim: "#B8860B"
  banner_text: "#FFF8DC"
  ui_accent: "#FFBF00"
  ui_label: "#DAA520"
  ui_ok: "#4caf50"
  ui_error: "#ef5350"
  ui_warn: "#ffa726"
  prompt: "#FFF8DC"
  input_rule: "#CD7F32"
  response_border: "#FFD700"
  status_bar_bg: "#1a1a2e"
  status_bar_text: "#C0C0C0"
  status_bar_strong: "#FFD700"
  status_bar_dim: "#8B8682"
  status_bar_good: "#8FBC8F"
  status_bar_warn: "#FFD700"
  status_bar_bad: "#FF8C00"
  status_bar_critical: "#FF6B6B"
  session_label: "#DAA520"
  session_border: "#8B8682"

spinner:
  waiting_faces:
    - "(⚔)"
    - "(⛨)"
  thinking_faces:
    - "(⌁)"
    - "(<>)"
  thinking_verbs:
    - "forging"
    - "plotting"
  wings:
    - ["⟪⚔", "⚔⟫"]
    - ["⟪▲", "▲⟫"]

branding:
  agent_name: "My Agent"
  welcome: "Welcome!"
  goodbye: "Goodbye!"
  response_label: " ⚕ Agent "
  prompt_symbol: "❯"
  help_header: "Commands"

tool_prefix: "┊"
```

## All fields are optional — missing values inherit from `default` skin

## Key Fields

- `colors` — hex values for all UI elements
- `spinner.waiting_faces` — shown while waiting for API responses
- `spinner.thinking_faces` — shown during reasoning
- `spinner.thinking_verbs` — random verb for spinner messages ("forging...", "plotting...")
- `spinner.wings` — [left, right] pairs decorating the spinner
- `branding.agent_name` — banner title
- `branding.response_label` — response box header
- `tool_prefix` — character prefix for tool output lines (default: ┊)
- `tool_emojis` — per-tool emoji overrides: `{terminal: "🖨️", web_search: "🔍"}`

## Activation

```bash
hermes config set display.skin mytheme
# or:
hermes config set display.skin mytheme --profile dennis
```

In-session: `/skin mytheme`

## Pitfalls

- **YAML only** — no JSON skins
- **Missing values inherit from default** — not from a parent skin
- **Skin names must be unique** across user + profile skins
- **Color values are hex** — `#RRGGBB` format
- **Gateway restart not needed** for skin changes — `/skin` works immediately
