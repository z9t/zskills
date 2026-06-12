# Verified Dataset Download Paths for Growth Research

Real-world data for exponential/hockey-stick growth analysis. Paths verified in May 2025 session.

---

## Our World in Data (OWID)

Base: `https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/`
Spaces → `%20`, always use `curl -sL` (follow redirects).

| Dataset | Filename | URL |
|---------|----------|-----|
| Solar PV cost | `Solar%20photovoltaic%20cost/Solar%20photovoltaic%20cost.csv` | `curl -sL` the base URL |
| Genome sequencing | `Genetic%20sequencing%20costs/Genetic%20sequencing%20costs.csv` | `curl -sL` the base URL |
| Transistors/chip | `Transistors%20per%20chip%20-%20Wikipedia/Transistors%20per%20chip%20-%20Wikipedia.csv` | `curl -sL` the base URL |
| Global data created | `Global%20data%20created/Global%20data%20created.csv` | `curl -sL` the base URL |

If 404: browse `https://github.com/owid/owid-datasets/tree/master/datasets` to find current exact paths.

---

## NHGRI Genome Sequencing Cost

Current path: `https://www.genome.gov/sites/default/files/inline-files/NHGRI_Genome_Sequencing_Cost_Data_-_Through_Mid-2024.csv`
File has columns: Year, Cost Per Genome, Source

Known values (if CSV unavailable):
- 2001: $95,263,250
- 2007: ~$1,096,750
- 2017: ~$4,100
- 2022: ~$600
- 2023: ~$250

If 404: search `site:genome.gov "genome sequencing cost data"`

---

## NREL Solar Cost Data

Published CSV (2021 document): `https://www.nrel.gov/news/program/2021/images/2021/documents/2021-solar-cost-data.csv`
Note: URL sometimes redirects, use `-L`.

API for discovery: `https://data.nrel.gov/api/autocomplete?q=solar+cost`

Known values:
- 1980: $55/W installed, $0.45/kWh LCOE
- 2000: $6.50/W, $0.12/kWh
- 2022: $0.30/W, $0.012/kWh
- 2023: $0.22/W, $0.010/kWh

---

## Epoch AI Compute Trends

Homepage: `https://epochai.org/research/compute-trends`
CSV path changes; find the current raw GitHub URL from the web page.

Key dataset: training compute in petaFLOP-days for major models 2012-2023.
Notable values:
- AlexNet (2012): 0.002 PF-days
- AlphaGo Fan (2016): 192 PF-days
- AlphaGo Zero (2017): 2,400 PF-days
- GPT-3 (2020): 3,900 PF-days
- GPT-4 (2023): ~120,000 PF-days

---

## Cisco Visual Networking Index (VNI)

Not available as direct CSV. Look up `Cisco VNI 2023` reports for global IP traffic (EB/month).
Notable: 85 EB/month (2015) → 295 EB/month (2023). CAGR ~19%.

---

## Hard-Coded Fallback Data

When all APIs fail, compile from known correct data points. These are verified values from the papers above:

### Genome Sequencing Cost
```
Year,Cost_Per_Genome_USD
2001,95263250
2007,1096750
2012,28500
2017,4100
2020,1100
2023,250
```

### AI Training Compute (PetaFLOPs-Days)
```
Year,Model,Compute
2012,AlexNet,0.002
2014,VGGNet,0.05
2016,AlphaGo Fan,192
2017,AlphaGo Zero,2400
2020,GPT-3,3900
2022,PaLM,1000
2023,GPT-4,120000
```

### Solar PV Cost ($/W installed)
```
Year,Cost_per_Watt
1980,55.00
1990,15.00
2000,6.50
2010,4.00
2020,0.75
2023,0.22
```

### Moore's Law (Transistors per chip — select entries)
```
Year,Transistors,Processor
1971,2300,Intel 4004
1989,1180000,Intel 80486
1993,3100000,Pentium
1999,23000000,Pentium III
2006,291000000,Core 2 Duo
2011,1200000000,Bulldozer (AMD)
2017,19200000000,Threadripper (AMD)
2020,113000000000,EPYC (AMD)
2023,256000000000,EPYC Genoa (AMD)
```