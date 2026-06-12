# NotebookLM MCP Data Science Plugin Recommendations

Query: "For a Hermes agent profile doing energy economics — wholesale electricity market analysis, ROI calculations for solar/battery, time-series data from InfluxDB, spike detection, cost optimisation — which data science plugins, skills, and toolsets should be configured?"

Date: 31 May 2026
Source: Hermes Agent Documentation notebook (14 sources), NotebookLM MCP async query

## NotebookLM Response

### 1. Jupyter & Data Analysis
- `jupyter-live-kernel` skill: bundled data-science catalog, enables iterative Python via live Jupyter kernel. Essential for interactive data exploration of electricity markets.
- `code_execution` toolset: gives agent access to `execute_code` tool. Recommended for filtering/reducing large datasets before they enter the context window. Valuable for processing wholesale market datasets to extract spike events without blowing out token budget.

### 2. Time-Series Databases & InfluxDB Integration
- No built-in InfluxDB tool or skill exists in Hermes documentation.
- MCP (Model Context Protocol) is the standard architecture for connecting agent to external databases.
- `fastmcp` skill: teaches agent how to build, test, and deploy FastMCP servers in Python. Wrap InfluxDB instance into an MCP server, securely exposing time-series queries as native tools.

### 3. Statistical Modelling & Visualisation
- Docker Terminal Backends: configure `TERMINAL_BACKEND=docker` and `TERMINAL_DOCKER_IMAGE` to supply a custom Docker image pre-loaded with data science stack (pandas, scipy, matplotlib). Agent uses `terminal` toolset and `jupyter-live-kernel` for robust models and visualizations in an isolated container.

### 4. ROI Calculations & Cost Optimisation
- `excel-author` skill: optional finance catalog. Builds headless, auditable Excel workbooks using openpyxl. Enforces strict financial modeling conventions (formulas over hardcodes, sensitivity tables). Perfect for battery/solar ROI models.
- `dcf-model` and `lbo-model` skills: Discounted Cash Flow and Leveraged Buyout frameworks. While tailored for corporate finance, they provide structured frameworks for revenue projections, cash sweeps, and IRR/MOIC sensitivity tables directly applicable to energy asset cost-optimization.

## Implementation Status (31 May 2026)
- `jupyter-live-kernel`: available locally, not yet enabled for clim
- `code_execution` toolset: added to clim config.yaml
- `fastmcp`: needs `hermes skills install` (timed out — network)
- Docker backend: `clim-ds.Dockerfile` created, not yet built
- `excel-author`, `dcf-model`, `lbo-model`: needs `hermes skills install`
- InfluxDB MCP server: `influxdb_energy_mcp.py` built — 6 tools, ready for fastmcp deployment
