# MCP + Docker Infrastructure for Clim (Energy Profile)

Built 31 May 2026.

## InfluxDB MCP Server

**File:** `~/.hermes/scripts/influxdb_energy_mcp.py`

6 MCP tools for querying Dr Tim's energy data:
- `energy_daily_summary` — daily grid import, solar, export
- `wholesale_price_spikes` — spike detection above threshold
- `battery_performance` — charge/discharge efficiency stats
- `solar_generation` — daily solar totals
- `grid_import_export` — net position, costs
- `raw_query` — arbitrary Flux queries

Dependencies: `influxdb-client`, `mcp` (FastMCP SDK).

Config via environment: `INFLUXDB_HOST`, `INFLUXDB_PORT`, `INFLUXDB_TOKEN`, `INFLUXDB_ORG`, `INFLUXDB_BUCKET`.

## Docker Data-Science Image

**File:** `~/.hermes/scripts/clim-ds.Dockerfile`

ARM64 image (Raspberry Pi compatible) with:
- pandas, numpy, scipy
- matplotlib, seaborn
- influxdb-client, openpyxl
- statsmodels, scikit-learn
- mcp SDK

Build: `docker build --platform linux/arm64 -t clim-ds:latest .`
Push to Pi: `docker save clim-ds:latest | ssh tim@192.168.4.75 docker load`

## Clim Config

```yaml
model:
  default: gpt-5.5
  provider: openai-codex
agent:
  max_turns: 90
display:
  skin: amber-gold
terminal:
  backend: docker
  docker_image: clim-ds:latest
toolsets:
  - hermes-cli
  - code_execution
mcp_servers:
  influxdb-energy:
    command: python3
    args: [influxdb_energy_mcp.py]
    env:
      INFLUXDB_HOST: "192.168.4.75"
      INFLUXDB_PORT: "8086"
```

## Pitfalls
- MCP server needs InfluxDB token from HA container config at runtime
- Docker image must be ARM64 for Pi deployment
- code_execution toolset is separate from jupyter-live-kernel skill
- fastmcp, excel-author, dcf-model, lbo-model all require network to install
