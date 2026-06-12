---
name: dad-onboarding
description: Automated onboarding for Dad's machines when they connect to the local network — profile deployment, backup, context DB, tools, and reference materials.
version: 2.0.0
platforms: [macos, linux]
metadata:
  hermes:
    tags: [dad, onboarding, macdaddy, mac-mini, hermes, fleet, tim]
---

# Dad Onboarding — Dr Tim's Machines

Dr Tim O'Shaughnessy — 60 Abbott St, Sandringham. Learned ancient Greek/Latin, wanted to be archaeologist. Uses 1Password + Apple Passwords. Barely knows what a Hermes profile is.

## Machines

- **macdaddy** (Mac-mini-2, macOS 25.3 ARM64, 192.168.4.45) — M2, 24GB RAM, 926GB SSD (~275GB free). SSH as `timoshaughnessy` via `~/.ssh/minidad_id_ed25519` key. The `~/.ssh/config` Host entry is `minidad`, NOT `macdaddy`. Local shell alias: `dad` → `ssh minidad` (in `~/.zshrc`).
- **Pi** (raspberrypi, Debian ARM64, 192.168.4.75) — 4GB RAM, 4 cores, 36GB free on 58GB SD. SSH via macdaddy relay: `ssh -i ~/.ssh/pi_sandringham tim@192.168.4.75`. 15 Docker containers running (Docker 29.4.3). Critical key is `pi_sandringham` on macdaddy — no direct remote SSH.

Network: 192.168.4.0/22, gateway 192.168.4.1. All IPs static.

## Hermes State

- Binary: `~/.hermes/hermes-agent/venv/bin/hermes` (NOT in PATH)
- 8 profiles: minimax27 (active), deepseek, gpt55, grok, scout + clim/eva/cass (deployed 31 May 2026)
- Minimax27 is the active profile — all session history lives there
- Claude Desktop installed, last used 30 April 2026

## Connection

The SSH config host is `minidad` (not `macdaddy`). From Max's machine:
```bash
# Direct IP (works if on LAN)
ssh -i ~/.ssh/minidad_id_ed25519 timoshaughnessy@192.168.4.45

# Via SSH config alias (Tailscale or LAN)
ssh minidad

# Via shell alias (in ~/.zshrc)
dad
```

The `dad` alias is defined as `alias dad="ssh minidad"` in `~/.zshrc`.

## Backup Workflow (ALWAYS FIRST)
```
mkdir -p ~/.hermes/profile-backups/YYYYMMDD-HHMMSS
# For each profile: sessions/, memories/, skills/, state.db, SOUL.md, config.yaml, .env
# Plus central sessions/, memories/, skills/, state.db
scp -r ... timoshaughnessy@192.168.4.45:~/.hermes/profile-backups/... dad-raw/
```

## Deploy Profiles
1. Export locally: `hermes profile export clim -o clim.tar.gz`
2. SCP to `/tmp/` on macdaddy
3. Import: `~/.hermes/hermes-agent/venv/bin/hermes profile import /tmp/clim.tar.gz`

## Skin Plumbing (critical)
- Each profile's skin engine looks in `HERMES_HOME/skins/` NOT root `~/.hermes/skins/`
- Copy skin YAML to each profile's skins dir
- Set in config.yaml: `display.skin: <name>`
- NEVER use `Initial Text: /skin` in iTerm2 profiles — broken pattern

## Context DB
Build from session files → SQLite with topic tags → export markdown → qmd index.
14 topics: powerwall, solar, energy_costs, home_assistant, grafana, influxdb,
pi_administration, modbus, alerts, united_energy, tesla_support, food_ordering,
email_automation, family.

## Tools Stack
- qmd: `npm install -g @tobilu/qmd` (needs Node.js via nvm)
- Ollama: `/Applications/Ollama.app/Contents/Resources/ollama serve &`
- Small model: `ollama pull llama3.2:3b` (2GB, concept grouping)
- Node.js: install via nvm (no sudo)
- DNSdish: binary at `~/.local/bin/dnsdish` (from release build, deploy via SCP)

## DNSdish — Local Level Domains (.tim)
Pi Docker services get hostnames via /etc/hosts entries:
```
pi.tim grafana.tim ha.tim portainer.tim influx.tim mqtt.tim pypowerwall.tim pihole.tim → 192.168.4.75
```
Config at `~/.config/dnsdish/services.json`. Apply with sudo: `sudo ~/.local/bin/dnsdish add <hostname> <ip>`.

## Pi Worker (cron-based)
Deployed `pi-worker.py` to Pi at `~/pi-worker.py`. Runs every 15 min via cron:
- Health checks: Docker containers (auto-restart if down), disk, memory, internet, SSH
- Energy snapshot: solar, grid import/export, battery SOC from InfluxDB
- Pushover alerts: only when issues detected (silent when healthy)
- Heartbeat every 6 hours
Needs Pushover credentials (token + user key) added to the script.

## Dr Tim's Projects
1. Powerwall 3 — 4.095kW solar, Amber Energy wholesale, monitoring via pypowerwall
2. Home Assistant + InfluxDB + Grafana on Pi
3. Pushover alerts via alert_agent.py
4. Choice Fresh Meals — weekly food ordering (Thursday 3pm cron, job 8a8738902253)
5. Email — Yahoo (timoos2@yahoo.com), credentials in root .env, NOT in minimax27

platforms: [macos, linux]
metadata:
  hermes:
    tags: [dad, onboarding, tailscale, scout, hermes, fleet]
---

# Dad Onboarding

When Tims Pi 5 or Mac Mini connects to the z9t.github tailnet, this fires automatically.

## Connection

The SSH config host is `minidad` (not `macdaddy`). From Max's machine:
```bash
# Direct IP (works if on LAN)
ssh -i ~/.ssh/minidad_id_ed25519 timoshaughnessy@192.168.4.45

# Via SSH config alias (Tailscale or LAN)
ssh minidad

# Via shell alias (in ~/.zshrc)
dad
```

The `dad` alias is defined as `alias dad="ssh minidad"` in `~/.zshrc`.

## Backup Workflow (ALWAYS FIRST)
```
mkdir -p ~/.hermes/profile-backups/YYYYMMDD-HHMMSS
# For each profile: sessions/, memories/, skills/, state.db, SOUL.md, config.yaml, .env
# Plus central sessions/, memories/, skills/, state.db
scp -r ... dad-raw/
```

## Deploy Profiles
1. Export locally: `hermes profile export clim -o clim.tar.gz`
2. SCP to `/tmp/` on macdaddy
3. Import: `~/.hermes/hermes-agent/venv/bin/hermes profile import /tmp/clim.tar.gz`

## Skin Plumbing (critical)
- Each profile's skin engine looks in `HERMES_HOME/skins/` NOT root `~/.hermes/skins/`
- Copy skin YAML to each profile's skins dir
- Set in config.yaml: `display.skin: <name>`
- NEVER use `Initial Text: /skin` in iTerm2 profiles — broken pattern

## Context DB
Build from session files → SQLite with topic tags → export markdown → qmd index.
Seen at `tim-context.db` — 16,060 messages across 14 topics.

## Tools Stack
- qmd: `npm install -g @tobilu/qmd` (needs Node.js via nvm)
- Ollama: `/Applications/Ollama.app/Contents/Resources/ollama serve &`
- Small model: `ollama pull llama3.2:3b` (2GB, concept grouping)
