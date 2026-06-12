# Macdaddy State — 31 May 2026

## Machines

- **macdaddy** (Mac-mini-2, macOS 25.3 ARM64, 192.168.4.45) — M2, 24GB RAM, 926GB SSD (~275GB free). SSH as `timoshaughnessy` via `~/.ssh/minidad_id_ed25519` key.
- **Pi** (raspberrypi, Debian ARM64, 192.168.4.75) — 4GB RAM, 4 cores, 36GB free on 58GB SD. SSH via macdaddy: `ssh -i ~/.ssh/pi_sandringham tim@192.168.4.75`. 15 Docker containers running (Docker 29.4.3).

## Profiles (8 total)
| Profile | Model | Notes |
|---------|-------|-------|
| minimax27 | MiniMax-M2.7 | Active, 20 sessions, 16MB state.db |
| clim | GPT-5.5 | Deployed 31 May, energy specialist |
| eva | GPT-5.5 | Deployed 31 May, email/comms |
| cass | GPT-5.5 | Deployed 31 May, knowledge curator |
| deepseek | deepseek-chat | Legacy |
| gpt55 | GPT-5.5 | 7 sessions |
| grok | grok-4-1-fast | 5 sessions |
| scout | GPT-5.5 | Recon, 1.8MB state.db, no .env |

## Services on Pi
15 Docker containers: homeassistant (:8123), grafana (:3000), influxdb (:8086), mosquitto (:1883/:9001), portainer (:9443), pypowerwall-mqtt, vaultwarden (:8083), pihole (:53/:8081), email-watcher, pdc-agent, energy-api (:8099), matter-server, unifi-network-application, unifi-db (:27017).

## DNSdish — .tim LLDs
Binary at `~/.local/bin/dnsdish`. Hosts ready for sudo activation:
```
pi.tim grafana.tim ha.tim portainer.tim influx.tim mqtt.tim pypowerwall.tim pihole.tim
```
All → 192.168.4.75. DNSdish config at `~/.config/dnsdish/services.json`.

## Pi Worker
`~/pi-worker.py` runs every 15 min via cron. Health checks (Docker, disk, memory, internet, SSH), auto-restart down containers, energy snapshot from InfluxDB, Pushover alerts. Needs Pushover credentials added.

## Tools
- Hermes: `~/.hermes/hermes-agent/venv/bin/hermes` (NOT in PATH)
- nlm 0.6.13: `~/.hermes/hermes-agent/venv/bin/nlm`
- qmd 2.5.3: `~/.local/bin/qmd` (via NVM node)
- Ollama: `/Applications/Ollama.app/Contents/Resources/ollama` with llama3.2:3b (2GB)
- Node.js v22.22.3: via NVM at `~/.nvm/`

## Knowledge Store
- `tim-context.db` (12MB): 16,060 sessions + 2,934 emails, 14 topic tags
- `~/know/tim-knowledge-store/`: 14 topic markdown files
- `~/know/reference-books/`: 28 reference books/papers (3MB)
- qmd collections: topics (12 files), emails, sessions

## Email
Yahoo: timoos2@yahoo.com. Credentials in root `.env` as EMAIL_SMTP_USER/EMAIL_SMTP_PASS. 12MB archive on T5 (Inbox headers + Sent full bodies, 2015-2026).

## Dr Tim
- Address: 60 Abbott Street, Sandringham VIC 3191
- Uses 1Password + Apple Passwords
- Powerwall 3 + 4.095kW solar, Amber Energy retailer
- Pushover for alerts
- Choice Fresh Meals — weekly food order (job 8a8738902253, Thursday 3pm)
