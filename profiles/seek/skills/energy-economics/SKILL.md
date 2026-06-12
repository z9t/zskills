---
name: energy-economics
description: Wholesale electricity market analysis, solar ROI, and cost optimisation for Australian NEM/Amber Energy users. Use when Dr Tim asks about costs, savings, spikes, payback periods, or whether to expand his solar/battery system.
---

# Energy Economics — Clim's Analytical Capability

## Context
Dr Tim is on Amber Energy (wholesale pass-through) with:
- 4.095kW solar array, Powerwall 3 battery
- Home Assistant + InfluxDB (Home_energy/Home) on Pi (192.168.4.75)
- Historical data: consumption, solar generation, battery charge/discharge, wholesale prices
- Scripts on Pi: `wholesale_price_agent.py`, `fetch_wholesale_cost.py`, `energy_summary.py`, `daily_energy_report.py`

## Wholesale Market Mechanics (Australian NEM)

### How Amber Works
- Amber passes through wholesale NEM spot prices directly to consumers
- Prices change every 30 minutes (48 trading intervals per day)
- Fixed subscription fee (~$19/month) + wholesale price per kWh
- Feed-in tariff (FiT) for solar exports: typically wholesale price minus a small margin

### Price Spikes
- Normal range: $50-300/MWh ($0.05-0.30/kWh)
- Spike threshold: >$1,000/MWh ($1.00/kWh)
- Cap: $15,000/MWh (administered price cap)
- Typical causes: heatwaves (AC demand), generator outages, transmission constraints, evening peak with low solar
- Frequency: 1-3 spike events per month in VIC, more in summer
- Duration: usually 30min-2hrs, rarely longer

### Capitalising on Spikes
- Battery required — export during spike, recharge when cheap
- Minimum viable: 10kWh+ battery (Powerwall 3 is 13.5kWh)
- Without battery: no way to time-shift exports
- With solar only: exporting during daytime when prices are typically LOW (solar flood)
- The arbitrage: charge battery from grid at 2am ($0.05/kWh) → export at 6pm spike ($15/kWh) → ~$200 profit per event

## Analysis Capabilities

### 1. Daily Cost Breakdown
Query InfluxDB for:
- Grid import (kWh × wholesale price per interval)
- Grid export (kWh × FiT per interval)  
- Solar self-consumed (avoided grid cost)
- Net daily cost

### 2. Spike Detection & Analysis
- Scan historical wholesale prices for spikes (>$1,000/MWh)
- Correlate with: day of week, temperature, time of day, season
- Estimate missed opportunity: if battery had exported during spike

### 3. ROI Calculator
For proposed system expansion:
- Additional solar panels: cost per watt installed × system size
- Additional battery: cost per kWh × capacity
- Calculate: annual savings from historical data × payback period
- ROI timeline: total cost ÷ annual savings

### 4. Solar Panel Market (requires live web search)
- Current Australian residential solar pricing: ~$0.80-1.20/watt installed
- Typical 6.6kW system: $4,500-6,500 AUD
- Check for: government rebates (STCs), state incentives, current deals
- Major retailers: SolarQuotes, Energy Matters, local installers

## Commands to Use
- SSH to Pi: `ssh -i ~/.ssh/pi_sandringham tim@192.168.4.75`
- Query InfluxDB: `influx query 'from(bucket:"Home_energy/Home") |> range(start: -30d) |> filter(fn: (r) => r._measurement == "wholesale_price")'`
- Run cost script: `python3 /home/tim/scripts/wholesale_price_agent.py`
- Run daily report: `python3 /home/tim/scripts/daily_energy_report.py`

## Pitfalls
- Wholesale prices are INCLUSIVE of GST in Amber's display but NEM data is exclusive — add 10%
- Feed-in tariff is NOT the wholesale price — Amber takes a cut (~1-2c/kWh)
- Battery round-trip efficiency: ~90% (Powerwall 3). 10% lost in arbitrage.
- Solar self-consumption varies by season — winter exports are near zero
- Dr Tim disabled import/export in May after a costly grid-charge night — check current permissions before calculating arbitrage

## Support Files
- `references/nem-wholesale-market.md` — Australian NEM mechanics, Amber model, spike characteristics, Dr Tim's setup
- `references/notebooklm-data-science-recommendations.md` — NotebookLM MCP recommendations for data science plugins
- `references/mcp-docker-infrastructure.md` — InfluxDB MCP server + Docker data-science image setup
- `references/dr-tim-reference-library.md` — Complete reference library: 17 books + 11 guides on macdaddy
- `scripts/influxdb_energy_mcp.py` — MCP server wrapping InfluxDB with 6 tools: daily summary, spikes, battery, solar, grid, raw query
