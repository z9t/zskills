# Dr Tim's Reference Library — Energy & Home Automation

All resources deployed to macdaddy at `~/know/reference-books/` and `~/know/reference-papers/`.

## Books (Anna's Archive)

### Energy & Battery
- **Battery-Powered Home** — Foolproof grid-tied lithium storage. Directly relevant to Powerwall 3.
- **Solar Electricity Handbook** (Boxwell) — Practical solar design and installation.
- **Solar Power DIY Guide** — From grid-tie to off-grid systems.
- **Deregulated Electricity Market** — Smart grid perspective. Covers NEM/wholesale mechanics.
- **Virtual Power Plant Integration** — Power Systems series. Future of distributed energy.
- **DERMS Voltage Management** — IEEE conference. Utility DER integration.
- **EMS Battery PV Hydrogen** — Energy management system optimisation.

### Home Automation & Monitoring
- **Home Assistant Smart Automation** — Configure, integrate, manage hardware/software.
- **RPi Monitoring with Prometheus & Grafana** — 2024 update. Directly matches his stack.
- **MQTT Essentials** — Lightweight IoT protocol. Matches his Mosquitto/Pi setup.
- **Getting Started with Grafana** — Real-time dashboards for operations.
- **Mastering InfluxDB** — Comprehensive guide. Matches his Home_energy/Home bucket.

### Infrastructure & Standards
- **Docker Compose Developer's Guide** — Multi-container orchestration. Portainer/Pi relevant.
- **AS 4777.1-2005** — Grid connection of energy systems via inverters. Australian standard.
- **AS 4777.3-2005** — Grid protection requirements. Australian standard.
- **Modbus TCP ISO Standard** — Industrial protocol reference for Powerwall direct connection.

### Data Analysis
- **Pandas Cookbook** — Time series analysis and data visualization with Python.

## Practical Guides (Web Downloads)
- Amber Energy wholesale pricing guide
- AEMO NEM data dashboard
- Clean Energy Council solar guide
- CSIRO battery storage report
- Home Assistant InfluxDB integration docs
- pypowerwall README
- InfluxDB Flux query guide
- Docker on Raspberry Pi
- Grafana InfluxDB tutorial
- Modbus TCP protocol spec

## Context Database
- `tim-context.db` — 16,060 session messages + 2,934 emails indexed across 14 topics
- Knowledge store at `~/know/tim-knowledge-store/` — per-topic markdown files for lmbook import
- qmd search index at `~/know/qmd-index/` — BM25 + vector search over all content
