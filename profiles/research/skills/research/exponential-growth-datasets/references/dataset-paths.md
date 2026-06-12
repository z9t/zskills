# Verified Dataset Download Paths

## Our World in Data (OWID)

OWID hosts many growth datasets at `raw.githubusercontent.com/owid/owid-datasets/master/datasets/`. Spaces in filenames encoded as `%20`. Always use `-L` (follow redirects):

```bash
# Solar PV cost
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Solar%20photovoltaic%20cost/Solar%20photovoltaic%20cost.csv" -o solar.csv

# Genome sequencing cost
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Genetic%20sequencing%20costs/Genetic%20sequencing%20costs.csv" -o genome.csv

# Transistor count (Moore's Law)
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Transistors%20per%20chip%20-%20Wikipedia/Transistors%20per%20chip%20-%20Wikipedia.csv" -o transistors.csv

# Internet users
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Internet/Internet.csv" -o internet.csv

# Scientific publications
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Scientific%20publications/Scientific%20publications.csv" -o papers.csv
```

If a specific path 404s, try the general listing:
`https://github.com/owid/owid-datasets/tree/master/datasets`

## NHGRI Genome Sequencing Cost

Current path (verified mid-2024):
```
https://www.genome.gov/sites/default/files/inline-files/NHGRI_Genome_Sequencing_Cost_Data_-_Through_Mid-2024.csv
```
If 404: search `site:genome.gov genome sequencing cost data csv`

## NREL Solar Data

- API: `https://data.nrel.gov/api/autocomplete?q=solar+cost`
- Published CSVs: `https://www.nrel.gov/news/program/2021/images/2021/documents/`
- Best historical reference: NREL "Benefits of Renewable Energy" page with historical cost charts

## Epoch AI Compute Trends

Check `https://epochai.org/research/compute-trends` — GitHub raw URLs change frequently.
Current known working path (verify before using):
```
https://raw.githubusercontent.com/Digital-Peak/AIcompute/main/data/compute_trends.csv
```
Alternative: search `epochai.org/research` for current GitHub link.

## Cisco VNI (Visual Networking Index)

Complete reports: `https://www.cisco.com/c/en/us/solutions/service-provider/visual-networking-index-vni/index.html`
Quick MBA data often at: `https://www.cisco.com/c/en/us/solutions/service-provider/vni-forecast-widget.html`

## TOP500 Supercomputers

List published twice yearly (June/November). CSV downloads at:
`https://www.top500.org/lists/top500/CSV/`
Direct: `https://www.top500.org/lists/top500/CSV/2024-11/`

## IEA Energy Data

Free registration at `data.iea.org`. Key datasets:
- Solar PV cost: `IEA_PVPS` reports
- Wind capacity: `GWEC` via IEA renewable statistics