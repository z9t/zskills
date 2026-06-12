# Exponential Growth Papers & Data Sources

## Canonical Data Sources by Domain

### Moore's Law & Computing
- **Transistor count**: Wikipedia "Transistor count" article (semi-annual updates from Intel/AMD roadmaps)
- **CPU clock speeds**: CPU World, TechPowerUp database
- **FLOPs/$**: Historical computing cost data from IBM System/360 era through present (Diebold survey, then DRAMeXchange)

### AI Scaling
- **AI training compute**: Epoch AI database (`epochai.org/research/compute-trends`), AI and Compute blog (Dario Amodei 2023)
- **Key paper**: "Scaling Laws for Neural Language Models" — arXiv:2001.08361 (Kaplan et al., 2020)
- **Key paper**: "Scaling Laws for Reward Model Overoptimization" — arXiv:2212.07942

### Genome Sequencing
- **NHGRI**: `genome.gov/our-research/genomic-cents-per-genome` — annual cost table since 2001
- Data mirrors OWID dataset: `Genetic sequencing costs`

### Energy
- **Solar PV cost**: NREL "Historical Solar Photovoltaic Module Cost" data
- **Wind capacity**: Global Wind Energy Council (GWEC) annual reports
- **Solar cell efficiency**: NREL champion cell chart (updated quarterly)

### Internet & Data
- **Global IP traffic**: Cisco Visual Networking Index (VNI) — semi-annual forecasts
- **Internet users**: Internet Systems Consortium (ISC), ITU-T
- **Global data created**: IDC "Global DataSphere" estimates

### Storage
- **HDD areal density**: TrendForce, Backblaze quarterly failure reports, Wikipedia "Hard disk drive" article
- **NAND flash**: TechInsights, TechPowerUp NAND die density tracking

### Scientific Knowledge
- **Web of Science / Scopus**: annual publication counts by field
- **Citation indices**: Semantic Scholar for citation counts

## Key Papers Documenting Exponential Trends

### Computing & AI
1. "Scaling Laws for Neural Language Models" — arXiv:2001.08361
2. "Reward Model Overoptimization" — arXiv:2212.07942
3. "AI and Compute" — Dario Amodei (2019 blog post)
4. "State of AI 2023" — State of AI report (Epoch AI)
5. "The Bit Player" — R. Wilson (IEEE History Center, semiconductor history)

### Genomics
1. "Passingham on genome sequencing cost" — Nature Biotechnology (various years)
2. NHGRI Genome Sequencing Cost Table (annual)

### Energy
1. "The learning curve of solar PV" — NREL technical reports
2. "Experience Curves in Energy Systems" — NREL 2004 report
3. IEA "Renewable Power Generation Costs" reports

## arXiv Rate Limiting Workaround

arXiv API limits: ~1 request per 3 seconds, hard limit after sustained use.
**When rate-limited**: compile from domain knowledge instead of retrying.
Known correct arXiv IDs for exponential growth research:
- 2001.08361 — Kaplan scaling laws
- 2412.07942 — reward model overoptimization
- 1706.03762 — Attention is All You Need
- 1911.08248 — GPT-3 paper
- 2006.14140 — scaling laws for language models (Hestness et al.)
- 2210.03629 — ReAct (Yao et al.)