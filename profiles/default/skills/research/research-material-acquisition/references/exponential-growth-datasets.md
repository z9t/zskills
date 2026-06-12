# Exponential Growth Dataset Notes

Use when compiling numerical CSV datasets documenting exponential, compounding, or hockey-stick growth across non-environmental domains.

## Canonical dataset ideas

### Computing & hardware

- `genome_sequencing_cost.csv` — cost per genome, NHGRI-style data.
- `moores_law_transistors.csv` — transistor count per chip.
- `dram_cost_per_gb.csv` — DRAM cost decline.
- `cpu_clock_speed_history.csv` — CPU clock speed over time.
- `computing_cost_performance.csv` — FLOPs/$.
- `hdd_storage_density.csv`, `nand_flash_density.csv`, `top500_supercomputing.csv`.

### AI, internet, biotech, knowledge

- `ai_training_compute.csv`
- `global_ip_traffic.csv`
- `internet_users_growth.csv`
- `crispr_synthesis_cost.csv`
- `scientific_papers_growth.csv`
- `global_data_created.csv`
- `bitcoin_network_hashrate.csv`
- `robot_density_korea.csv`

## Workflow

1. Try verified direct dataset paths first, especially OWID/NHGRI/NREL-style paths when available.
2. If APIs are blocked, compile from canonical public numbers with explicit year/value/source rows.
3. Prefer concrete datasets over papers about the phenomenon.
4. Write clean CSVs with headers and source column.
5. Report limitations and whether data was directly downloaded or manually compiled from canonical published values.

## Most graphable examples

- Genome sequencing cost: steep multi-order-of-magnitude decline.
- AI training compute: rapid post-2012 rise.
- DRAM cost per GB: multi-decade decline.
- Bitcoin hashrate: sharp ASIC-era growth.
