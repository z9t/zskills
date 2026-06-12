---
name: exponential-growth-datasets
description: "Compile numerical CSV datasets documenting exponential/hockey-stick growth across non-environmental domains. Use when user asks for '50 scientific papers with data', 'data for line graphs', or similar."
platforms: [macos, linux, windows]
---

# Exponential Growth Dataset Compilation

Compile numerical CSV datasets documenting exponential, compounding, or hockey-stick growth across non-environmental domains. Used when user asks for "50 scientific papers with data", "data for line graphs", "exponential growth trends", or similar — particularly when APIs (arXiv, Semantic Scholar) are rate-limited or unavailable.

## Workflow

1. **Check sci-papers skill** first — it has verified OWID/NHGRI/NREL download paths for several key datasets. Try those first.
2. **If APIs blocked**: fall back to domain knowledge compilation — write CSV files with well-established numbers from canonical sources.
3. **Prefer real data** with specific years and numbers over theoretical papers.
4. **Non-environmental domains**: computing, genomics, energy, internet, robotics, knowledge production, finance, biotechnology.

## Key Datasets (Domain Knowledge)

When APIs are down and OWID paths 404, these are the canonical compilations:

### Computing & Hardware
- `genome_sequencing_cost.csv` — $/genome 2001-2023 (NHGRI data, steepest cost decline known)
- `moores_law_transistors.csv` — transistor count per chip 1971-2023 (Intel processors)
- `dram_cost_per_gb.csv` — $/GB of DRAM 1974-2023 (Diebold survey, DRAMeXchange)
- `cpu_clock_speed_history.csv` — MHz 1985-2023 (Intel/AMD roadmaps)
- `computing_cost_performance.csv` — FLOPs/$ 1960-2023 (IBM 7090 to Zen 4)
- `hdd_storage_density.csv` — Gbps/in² 1980-2024 (magnetic recording roadmaps)
- `nand_flash_density.csv` — Gbps/die 1991-2024 (3D NAND scaling)
- `top500_supercomputing.csv` — HPC PFLOPS 1993-2024 (TOP500 list)

### AI & Internet
- `ai_training_compute.csv` — petaFLOPs-days per major model 2012-2023 (LLM scaling)
- `global_ip_traffic.csv` — EB/month 2015-2024 (Cisco VNI)
- `internet_users_growth.csv` — millions of users 1990-2023 (ISC/ITU)

### Energy
- `solar_pv_cost_history.csv` — $/W and LCOE 1980-2023 (NREL historical data)
- `global_wind_capacity.csv` — GW installed 1990-2023 (GWEC)
- `solar_cell_efficiency.csv` — % efficiency 1976-2024 (NREL champion cells)

### Genomics & Biotech
- `crispr_synthesis_cost.csv` — $/kb for oligo synthesis 2013-2024 (IDT, Twist pricing)

### Knowledge & Data
- `scientific_papers_growth.csv` — papers/year 1950-2022 (Web of Science)
- `scopus_annual_papers.csv` — papers/year 1995-2022 (Scopus)
- `global_data_created.csv` — ZB created 2010-2025 (IDC estimates)
- `bitcoin_network_hashrate.csv` — TH/s 2010-2024 (Bitcoin network)

### Robotics
- `robot_density_korea.csv` — robots per 10k workers 1993-2023 (IFR, JAFRAS)

## Output Location
Write all CSVs to `/Users/max/Downloads/` with clean headers: Year, numeric value, source.

## Most Graphable (dramatic hockey sticks)
1. Genome sequencing: $95M → $250 (22 years, order-of-magnitude per decade)
2. AI training compute: 0.002 → 400,000 PF-days (11 years, 3.5-month doubling)
3. DRAM cost: $306K → $0.003/GB (50 years, 7 orders of magnitude)
4. Bitcoin hashrate: 0.001 → 600K TH/s (14 years, ASIC explosion)

## References

- `references/exponential-growth-papers.md` — paper list + data sources
- `references/dataset-paths.md` — verified OWID/NHGRI/NREL download paths (from sci-papers skill)