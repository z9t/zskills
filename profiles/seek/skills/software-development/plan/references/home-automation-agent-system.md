# Home Automation Agent System — Design Patterns

Condensed from building Dad's HomeOps system (2026-05-20). Reusable patterns
for multi-agent home automation with Hermes + Kanban.

## Architecture Principles

### One Entry Point
The user opens ONE thing. Behind the scenes, agents route to specialists.
Never expose the fleet. The user talks to "Home" or "SOOP" — a single name,
a single chat, a single dashboard. Telegram or web chat, not terminal commands.

### Stealth Deployment
Don't announce features. Let them emerge. "Oh, it can also play music — it
noticed you listen to Van Morrison on Thursdays." Personalities appear as
natural capabilities, not as named agents with job titles.

### Subtlety Over Performance
For personal/lifestyle features: Gilgamesh quotes appear occasionally, not
daily. Etymology drops naturally in conversation, not as a "word of the day"
feature. Let the user discover the depth. If they don't bite — wait a week.

### Gradual Rollout
Ship 2 features at a time. Watch reactions. Adjust. Never launch 10 things
on day one. The user needs time to trust the system before it gets clever.

## Profile Design

### Minimal Fleet
2-3 profiles max for a home system:
- One front-door profile (user talks to this)
- One or two background specialists (music, legal)
- No orchestrator the user sees

### Name Selection
- Names that aren't trying too hard. Normal-sounding. No classical references
  unless the user shares that interest and would appreciate the nod.
- If the user has existing branding they like (SOOPBar), reuse it.
- Agent names are for the system, not for the user. User sees one name.

### Model Tiers
For home automation on Raspberry Pi:
- Front-door: GPT-5.5 or DeepSeek Chat (moderate cost)
- Background workers: MiniMax M2.7 or DeepSeek Chat (cheapest)
- Data collection scripts: `no_agent=true` mode (zero LLM cost)

## Data Collection

### no_agent Scripts
Cron jobs that collect data WITHOUT spinning up the LLM. Only when thresholds
breach does an agent get invoked. Patterns:
- Poll APIs (Tesla Powerwall, Pi-hole, energy prices)
- Run system checks (df, temp, uptime)
- Diff network scans against last known state
- Deliver results to InfluxDB + check thresholds

### Threshold-Based Alerting
Script collects data → checks thresholds → if breached, creates Kanban Triage
card → agent picks up → investigates → resolves or escalates to human.

## Dashboard Skinning

### Theme
YAML file at `~/.hermes/dashboard-themes/<name>.yaml`. Warm browns, compact
density, zero radius for austere look. Hide admin tabs (Analytics, Models,
Config, Keys, Docs) via `customCSS`. Keep user-facing tabs (Kanban, Sessions,
Logs, Skills, Cron).

### Plugin
Directory at `~/.hermes/plugins/<name>/dashboard/` with `manifest.json` +
`dist/index.js`. Use `tab.override: "/"` to replace home page. Plugin SDK at
`window.__HERMES_PLUGIN_SDK__` provides React + components (Card, Badge, etc.).
Custom page shows Kanban board + status badges + quick actions.

## Reconnaissance Pattern (Scout)

### Remote Recon
1. SSH into target system with pre-shared key
2. Map network (nmap), check containers (docker ps), audit Home Assistant
3. Install Tailscale for persistent access
4. Deploy profiles remotely via scp
5. Report findings via Telegram

### Evolving Agent
Scout starts as recon → evolves into permanent tech assistant:
- System health monitoring
- Adware/malware scans
- Duplicate file detection
- Email cleanup suggestions
- Software update checks
- Proactive issue flagging

## Music Integration

### YouTube Music Pattern
- yt-dlp extracts playlist metadata (artist, title) without browser
- YouTube Data API v3 for search
- Seed taste from existing playlist (92 tracks in Dad's case)
- Key artists → related artists with similar characteristics
- Curated feel, not algorithmic. "Record-collector friend, not streaming service"

### Ritual Automation
Cron-triggered scene: lights dim → playlist pushes to speaker → recipe
suggestion via Telegram. Thursday martini night pattern. Time-based,
mood-aware, understated.

## Siri Integration

### Voice Trigger Flow
"Hey Siri, talk to SOOP" → macOS Shortcut → `hermes -p soop chat --voice`
→ STT listens → agent responds via TTS. Critical for bed-bound users.

### Shortcut Recipe
- Name: "Talk to SOOP"
- Action: Run Shell Script → `/path/to/hermes -p soop chat --voice`
- Optional one-shot: "Ask SOOP what's my battery" → `hermes -p soop chat -q "$1"`

## Delivery

### Profile Distribution
Package as `github.com/z9t/<name>` with distribution.yaml. Install via
`hermes profile install`. Recipient provides their own API keys via
`.env.EXAMPLE` → `.env`.

### What to Include
- SOUL.md (personality)
- config.yaml (model, toolsets, plugins)
- skills/ (domain-specific)
- cron/ (scheduled jobs)
- scripts/ (data collection)
- skins/ or dashboard-themes/ (visual theming)
- .env.EXAMPLE (API key template)
- README.md (no jargon, no terminal commands unless essential)

## Pitfalls

- **Too many scheduled messages = spam.** Dad will tune out. 3-4 cron jobs max
  for personal layer.
- **Classical references too soon.** Let practical features settle first (week 1:
  battery, calendar, nurses). Week 2+: one Gilgamesh quote, see if he bites.
- **Dashboard tab hiding too aggressive.** Only hide admin/config tabs. Keep
  Logs, Cron, Skills, Plugins, Profiles — user might want them.
- **Wrong network for SSH.** Always install Tailscale during recon so remote
  access works regardless of network topology.
- **API keys not in profile .env.** Profile-specific `.env` file needed on
  target machine, not just shared `~/.hermes/.env`.
