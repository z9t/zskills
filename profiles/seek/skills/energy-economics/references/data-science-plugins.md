# NotebookLM Data Science Plugin Recommendations for Energy Economics

Source: Hermes Agent Documentation NotebookLM query, 31 May 2026.

## Recommended Stack for Clim Profile

### 1. Jupyter & Data Analysis
- **`jupyter-live-kernel`** skill (bundled `data-science` catalog): iterative Python via live Jupyter kernel for interactive energy data exploration
- **`code_execution`** toolset: `execute_code` tool for filtering/reducing large wholesale market datasets before context window ingestion

### 2. Time-Series & InfluxDB Integration
- **`fastmcp`** skill (optional): build InfluxDB MCP server exposing time-series queries as native tools
- No built-in InfluxDB tool exists — MCP is the standard integration path
- MCP server skeleton created at: `~/.hermes/scripts/influxdb_energy_mcp.py`

### 3. Statistical Modelling & Visualisation
- **Docker Terminal Backend**: `TERMINAL_BACKEND=docker` with custom image (`clim-ds:latest`) pre-loaded with pandas, scipy, matplotlib
- Dockerfile at: `~/.hermes/scripts/clim-ds.Dockerfile` (ARM64 for Raspberry Pi)
- Isolates heavy computation, prevents host environment pollution

### 4. ROI Calculations & Cost Optimisation
- **`excel-author`** skill (optional `finance` catalog): headless Excel workbooks with blue/black/green conventions, formulas over hardcodes, sensitivity tables
- **`dcf-model`** skill: discounted cash flow — revenue projections, WACC, terminal value, Bear/Base/Bull scenarios
- **`lbo-model`** skill: leveraged buyout — sources & uses, debt schedule, IRR/MOIC sensitivity
- All three applicable to battery/solar ROI analysis

### 5. Configuration Pattern
```yaml
# clim/config.yaml
toolsets:
  - code_execution
  - hermes-cli
terminal:
  backend: docker
  docker_image: clim-ds:latest
mcp_servers:
  influxdb-energy:
    command: python3
    args: [influxdb_energy_mcp.py]
display:
  skin: amber-gold
```
