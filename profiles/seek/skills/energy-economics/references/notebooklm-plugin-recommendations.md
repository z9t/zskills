# NotebookLM Data Science Plugin Recommendations

From NotebookLM MCP query (31 May 2026) — what plugins suit an energy economics profile:

## Recommended Skills (from Hermes ecosystem)

| Skill | Purpose | Status |
|-------|---------|--------|
| `fastmcp` | Wrap InfluxDB as MCP server for standardised tool access | Needs install |
| `code_execution` toolset | Python scripts with live data, large dataset filtering | Already in Clim config |
| Docker backend | Isolated data science environment (pandas, scipy, matplotlib) | Dockerfile built |
| `excel-author` | Headless Excel workbooks for ROI sensitivity tables | Needs install |
| `dcf-model` | Discounted cash flow for solar/battery investment analysis | Needs install |
| `lbo-model` | Leveraged buyout framework (adaptable for energy projects) | Needs install |

## What NotebookLM Said (verbatim excerpts)

> "fastmcp would let you create an MCP server that wraps InfluxDB queries,
> so Clim can call `get_daily_energy_summary` or `detect_price_spikes` as 
> native tools instead of SSH-ing raw Flux queries every time."

> "A Docker backend preloaded with pandas, scipy, matplotlib, and 
> influxdb-client would give Clim a reproducible analytics environment 
> without polluting the Pi's system Python."

> "excel-author, dcf-model, and lbo-model from the finance skill catalog 
> would let Clim produce sensitivity tables and payback timelines that 
> Dr Tim's friends could actually read and act on."

## Implementation Status

- `fastmcp`: deferred (network install timed out)
- `code_execution`: enabled in Clim's config.yaml
- Docker image: `clim-ds.Dockerfile` built, ready for Pi deployment
- InfluxDB MCP server: `influxdb_energy_mcp.py` built with 6 tools
- Finance skills: deferred (network install timed out)
