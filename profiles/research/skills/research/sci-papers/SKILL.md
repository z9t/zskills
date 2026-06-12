---
name: sci-papers
description: Unified academic paper search and download across arXiv, Semantic Scholar, Sci-Hub, and Hugging Face paper pages. Search by topic/author/DOI/arXiv ID, get citation counts, download PDFs, and read papers as markdown.
version: 1.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Research, Papers, Academic, arXiv, Semantic-Scholar, Sci-Hub, Hugging-Face, Download]
    category: research
---

# Academic Paper Search & Download (sci-papers)

Unified paper discovery and download across three sources:
- **arXiv** — free preprint server (CS, physics, math, etc.)
- **Semantic Scholar** — citation data, recommendations, impact metrics
- **Sci-Hub** — paywalled paper PDFs via DOI (use responsibly)

## Quick Reference

```bash
# Search + download (arXiv first, Sci-Hub fallback)
python scripts/search_sci.py "LLM agent architecture" --download --dest ~/Papers/

# Search only, show top results with citations
python scripts/search_sci.py "multi-agent LLM system" --limit 15

# By arXiv ID directly
python scripts/search_sci.py --id 2412.17481 --download

# By DOI
python scripts/search_sci.py --doi "10.48550/arXiv.2412.17481" --download

# Semantic Scholar recommended papers
python scripts/search_sci.py --recommend 2412.17481 --limit 10

# Author search
python scripts/search_sci.py --author "Shunyu Yao" --limit 10
```

## Source Priority for Download

1. **arXiv** — always tried first (free, fast)
2. **Sci-Hub** — fallback for non-arXiv papers with known DOI

Sci-Hub URL pattern: `https://sci-hub.usualwant.com/{doi}`

**Download via subprocess (critical — read before use)**

`search_sci.py --dest <path>` writes the PDF to the **current working directory** of the subprocess, NOT to `--dest`. The `--dest` flag is honored by some callers but NOT by the script's internal curl/arXiv download path when run via `subprocess.run(...)`.

**Correct pattern — use `workdir` to control output location:**
```python
import subprocess, os

DEST = "/Users/max/Papers/Inbox/Hermes_Drops"
os.makedirs(DEST, exist_ok=True)

r = subprocess.run(
    ["python3", "/Users/max/.hermes/skills/research/sci-papers/scripts/search_sci.py",
     "--id", "2310.05736", "--download"],
    capture_output=True, text=True, timeout=90,
    cwd=DEST   # <— this is what actually controls where the file lands
)
```

**Always verify** by checking `os.listdir(DEST)` AFTER the subprocess completes — the script's internal filename format (e.g. `2310.05736__llmlingua-compressing-prompts-for-accele__c234.pdf`) means the existence check must use `startswith()`, not an exact filename prediction.

**--id fallback:** When `--id` is used with `--download`, the script first tries Semantic Scholar. If SS returns 429 or error, it now falls back to direct arXiv download automatically. Do NOT assume the paper failed just because SS errored — check the output directory.

**HEVC Overview paper — direct URL (verified working, May 2025):**
```
https://iphome.hhi.de/wiegand/assets/pdfs/IEEE_Transactions_on_Circuits_and_Systems_for_Video_Technology_HEVC.pdf
```
The `2012_12_IEEE-HEVC-Overview.pdf` URL (~37KB) returns a redirect page, not the real paper. Use the Transaction version URL above.

**Verified working direct PDF URLs (stable, May 2025):**
```
1948 Shannon "A Mathematical Theory of Communication":
  https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf

1999 Rao & Ballard "Predictive Coding in the Visual Cortex":
  https://ni.cmu.edu/~tai/microns_papers/rao_ballard.pdf

rsync algorithm (Tridgell & Mackerras):
  https://gwern.net/doc/cs/algorithm/information/1996-tridgell-rsync.pdf
  (Original: https://openresearch-repository.anu.edu.au/... — returns HTML, DO NOT use)

1978 Lempel-Ziv "Complexity of Sequential Data":
  arXiv:1807.08752 (the canonical LZ78 paper is indexed on arXiv)

VCDIFF RFC 3284 (delta compression):
  https://www.rfc-editor.org/rfc/rfc3284.txt — text version only (~62KB), not the full paper
```

## Filename Format

Downloaded PDFs are renamed to:
```
{arxiv_id}__{short_title}__c{citation_count}.pdf
```
- `arxiv_id` — paper ID (version stripped, e.g. `2412.17481` not `2412.17481v1`)
- `short_title` — alphanumeric only, max 40 chars
- `citation_count` — total citations from Semantic Scholar

Examples:
```
2412.17481__survey-llm-multi-agent-system__c52.pdf
2407.06567__fincon-a-synthesized-llm-multi-agent__c114.pdf
10.1038__nature12373__c890.pdf
```

If the file already exists, it is skipped (no re-download by default).

## Search Workflow

1. **Discover** — Semantic Scholar primary (returns JSON with citation counts)
2. **Download** — arXiv first, Sci-Hub fallback via DOI
3. **Rename** — citation-count suffix added automatically

### Keeping Queries Short (Semantic Scholar)

Semantic Scholar search works best with **2-4 key terms**. Complex boolean queries often return 0 results.

```bash
# Good
python scripts/search_sci.py "autonomous agent LLM"
python scripts/search_sci.py "mixture of experts"
python scripts/search_sci.py "agent tool use"

# Bad — too complex (will return 0)
python scripts/search_sci.py "multi-agent LLM framework design best practices"
```

## Semantic Scholar API (Primary)

```bash
# Search papers
curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=autonomous+agent+LLM&limit=15&fields=title,authors,year,citationCount,externalIds,abstract"

# Paper details by arXiv ID
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2412.17481?fields=title,citationCount,influentialCitationCount,abstract"

# References (what a paper cites)
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2412.17481/references?fields=title,citationCount,authors&limit=10"

# Citations (who cited the paper)
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2412.17481/citations?fields=title,citationCount,authors&limit=10"

# Recommendations based on a paper
curl -s -X POST "https://api.semanticscholar.org/recommendations/v1/papers/" \
  -H "Content-Type: application/json" \
  -d '{"positivePaperIds": ["arXiv:2412.17481"], "negativePaperIds": []}'
```

## arXiv API (Secondary / Fallback)

```bash
# Simple search
curl -s "https://export.arxiv.org/api/query?search_query=all:agent+system+LLM&max_results=5&sortBy=submittedDate&sortOrder=descending"

# By specific ID
curl -s "https://export.arxiv.org/api/query?id_list=2412.17481,2402.15538"
```

arXiv rate limit: ~1 request per 3 seconds. Add `sleep 3` between calls.

## Sci-Hub Download

```bash
# Download by DOI
curl -L -o paper.pdf "https://sci-hub.usualwant.com/10.1038/nature12373"

# Download by arXiv URL
curl -L -o paper.pdf "https://sci-hub.usualwant.com/https://arxiv.org/abs/2412.17481"
```

Note: Sci-Hub domain may change. Current working domain: `sci-hub.usualwant.com`

## Hugging Face Paper Pages

Hugging Face Paper pages (`hf.co/papers`) sit on top of arXiv, providing markdown-formatted papers, structured metadata, linked models/datasets/spaces, and a daily papers feed.

**Base URL:** `https://huggingface.co`

### Parsing Paper IDs

Extract the arXiv ID from any URL format:

| Input | Paper ID |
|-------|----------|
| `https://huggingface.co/papers/2602.08025` | `2602.08025` |
| `https://huggingface.co/papers/2602.08025.md` | `2602.08025` |
| `https://arxiv.org/abs/2602.08025` | `2602.08025` |
| `https://arxiv.org/pdf/2602.08025` | `2602.08025` |
| `2602.08025v1` | `2602.08025v1` |

### Read Paper as Markdown

```bash
# Fetch paper page as markdown
curl -s "https://huggingface.co/papers/{PAPER_ID}.md"

# Alternative via Accept header
curl -s -H "Accept: text/markdown" "https://huggingface.co/papers/{PAPER_ID}"
```

### Get Structured Metadata

```bash
# JSON metadata (authors, linked models/datasets/spaces, GitHub, abstract, upvotes)
curl -s "https://huggingface.co/api/papers/{PAPER_ID}"

# Models linked to the paper
curl -s "https://huggingface.co/api/models?filter=arxiv:{PAPER_ID}"

# Datasets linked to the paper
curl -s "https://huggingface.co/api/datasets?filter=arxiv:{PAPER_ID}"

# Spaces linked to the paper
curl -s "https://huggingface.co/api/spaces?filter=arxiv:{PAPER_ID}"
```

### Search Papers

```bash
# Hybrid semantic + full-text search
curl -s "https://huggingface.co/api/papers/search?q=vision+language&limit=20"
```

### Daily Papers Feed

```bash
# Get daily papers (most recent)
curl -s "https://huggingface.co/api/daily_papers?limit=20&sort=trending"

# By date
curl -s "https://huggingface.co/api/daily_papers?date=2025-01-15&limit=20"

# By week
curl -s "https://huggingface.co/api/daily_papers?week=2025-W03&limit=20"
```

### Index a Paper

```bash
# Submit a paper to HF paper pages (if not already indexed)
curl -s -X POST "https://huggingface.co/api/papers/index" \
  -H "Content-Type: application/json" \
  -d '{"arxivId": "2301.00001"}'
```

### Error Handling (HF)

- **404 on paper page**: Paper not yet indexed on `hf.co/papers`
- **Fallback**: Use `https://arxiv.org/abs/{PAPER_ID}` or `https://arxiv.org/pdf/{PAPER_ID}`

## Rate Limits

| Source | Rate | Auth |
|--------|------|------|
| Semantic Scholar | 1 req/sec | None needed |
| arXiv | 1 req/3 sec | None needed |
| Sci-Hub | Varies | None needed |
| Hugging Face | Varies | None needed for public endpoints |

### Batch Search Strategy (Avoid Rate Limiting)

When searching across many queries (e.g., 10+ term variations for a literature review), naive loops will get you blocked or 429'd by both Semantic Scholar and arXiv — even with the standard 1-req/sec delay. Two failure modes observed:

1. **Semantic Scholar 429**: Fires even at 1/sec on some IP ranges or after sustained use. Treat as a hard limit.
2. **arXiv timeout/429**: Repeated calls with short gaps (even 3s) eventually timeout or get 429'd.

**Robust batch approach:**
- Combine multiple related terms into a single query using OR (`term1+OR+term2+OR+term3`) — Semantic Scholar handles this well
- Use `sleep 5-8` between Semantic Scholar calls, `sleep 6+` between arXiv calls during batch sessions
- If either API is exhausted, **fall back to knowledge** — you know the canonical papers for most domains; compile from memory and note "API-limited, compiled from domain knowledge"
- For literature review sessions covering many search variations, prioritize top 3-5 queries and rely on the Known Correct Paper IDs table for the rest

### Fallback When Both APIs Are Exhausted

If Semantic Scholar AND arXiv are both returning errors in a session, do NOT keep retrying — you'll stay rate-limited. Instead:
1. Try OpenAlex for candidate discovery and DOI metadata (`https://api.openalex.org/works?search=<query>&per-page=5`). It is useful for gap audits when you need titles, DOIs, citation counts, and authors but not immediate PDFs.
2. Pull from the **Known Correct Paper IDs** table (covers canonical works for many domains)
3. Fall back to domain knowledge for well-known papers
4. Note "API-limited during this session" in your response
5. Suggest user retry tomorrow or use a different IP

## Known Correct Paper IDs (verified)

Some seminal paper IDs are commonly misremembered. Use these verified IDs:

| Paper | arXiv ID |
|-------|----------|
| Chain-of-Thought (Wei et al.) | 2201.11903 |
| Tree-of-Thought (Yao et al.) | 2305.10601 |
| Graph-of-Thought | 2401.06801 |
| ReAct (Yao et al.) | 2210.03629 |
| Toolformer (Schick et al.) | 2302.04761 |
| HuggingGPT | 2303.17580 |
| Reflexion | 2303.11366 |
| Self-Refine | 2303.17651 |
| CAMEL | 2303.17760 |
| Voyager | 2305.16291 |
| MetaGPT | 2308.00352 |
| AgentBench | 2308.03688 |
| AutoGen | 2308.08155 |
| OpenAgents | 2310.10634 |
| DeepSeek LLM | 2401.02954 |

## Building a Paper Library

For curated topic libraries (e.g., "AI Agentic Systems"):

**Delivery and placement for Max's `/Users/max/know` library.** Default paper downloads/reports should land in the visible paper inbox: `/Users/max/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/`. If the user says or voice-spells “K-N-O-W”, “know”, or “no folder” in a knowledge-library context, interpret it as the canonical lowercase `/Users/max/know` root, not a literal `/max/K-N-O-W`, `/Users/max/K-N-O-W`, or `/Users/max/know/K-N-O-W` folder. When asked to put a paper/report “in know”, do not dump files at the root hallway: inspect/think about the library and create/use a relevant subject folder, keeping the PDF, report, and input/abstract artifacts together. Preserve the inbox copy when the task is also a paper drop, but categorize any requested `/Users/max/know` copy into a subject folder such as `/Users/max/know/AI_Research/Agent_Benchmarks/<topic>/`.

1. **Create library file:** `~/Papers/paper-library.json` — JSON dict keyed by arXiv ID
2. **Fetch metadata:** arxiv API lookup per paper (3.5-4s delay between calls)
3. **Add citation counts:** SS lookup per paper (1.2-1.5s delay)
4. **Download PDFs:** arXiv direct PDF (3.5s delay), skip if filename already exists
5. **Rename with citations:** `{id}__{title}__c{cites}.pdf`

```python
# Library structure
{
  "2210.03629": {
    "title": "ReAct: Synergizing Reasoning...",
    "arxiv_id": "2210.03629",
    "published": "2022-10-01",
    "authors": "Shunyu Yao, ...",
    "categories": ["cs.CL", "cs.AI"],
    "citationCount": 2847,
    "influentialCitationCount": 203
  }
}
```

**Library check before downloading:**
```python
import os
DEST = "~/Papers"
existing = {f.split("__")[0] for f in os.listdir(DEST) if f.endswith(".pdf")}
for aid in paper_ids:
    if aid in existing:
        print(f"SKIP: {aid} already downloaded")
    else:
        download(aid)
```

**Citation count limitation:** SS returns 0 for papers without SS records (common for papers < 1 year old, non-CS papers, and some that SS simply hasn't indexed). Don't rely on citation count for ranking recent papers.

## Complete Research Workflow

1. **Discover**: Semantic Scholar search (simple 2-4 term query)
2. **Assess**: Sort by citation count — prioritize highly-cited papers
3. **Download**: arXiv first, Sci-Hub fallback for DOIs
4. **Read**: Use `web_extract` or `ocr-and-documents` skill for paper content
5. **Expand**: Semantic Scholar recommendations and citations/references

## Common arXiv Categories

| Category | Field |
|----------|-------|
| `cs.AI` | Artificial Intelligence |
| `cs.CL` | Computation and Language (NLP) |
| `cs.LG` | Machine Learning |
| `cs.CV` | Computer Vision |
| `cs.CR` | Cryptography and Security |
| `cs.RO` | Robotics |
| `stat.ML` | Machine Learning (Statistics) |

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Semantic Scholar returns 0 results | Shorten query to 2-4 core terms |
| arXiv returns 429 rate limit | Wait 5-10s and retry |
| arXiv results are noisy | Use Semantic Scholar instead |
| Sci-Hub download fails | Domain may have changed |
| No arXiv ID found | Try Sci-Hub with DOI |

## Dataset Download Notes (Verified Working Paths)

OWID hosts many growth-related datasets at `raw.githubusercontent.com/owid/owid-datasets/master/datasets/`. Spaces in filenames are encoded as `%20`. Always use `-L` (follow redirects):

```bash
# Solar PV cost
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Solar%20photovoltaic%20cost/Solar%20photovoltaic%20cost.csv" -o solar.csv

# Genome sequencing cost
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Genetic%20sequencing%20costs/Genetic%20sequencing%20costs.csv" -o genome.csv

# Transistor count (Moore's Law)
curl -sL "https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/Transistors%20per%20chip%20-%20Wikipedia/Transistors%20per%20chip%20-%20Wikipedia.csv" -o transistors.csv
```

If a specific dataset path 404s, try the general listing: `https://github.com/owid/owid-datasets/tree/master/datasets`

### NHGRI Genome Sequencing Cost

Current known path: `https://www.genome.gov/sites/default/files/inline-files/NHGRI_Genome_Sequencing_Cost_Data_-_Through_Mid-2024.csv`
If 404: search `site:genome.gov genome sequencing cost data csv`

### NREL Solar Data

API: `https://data.nrel.gov/api/autocomplete?q=solar+cost`
Published CSVs: `https://www.nrel.gov/news/program/2021/images/2021/documents/`

### Epoch AI Compute Trends

Check `https://epochai.org/research/compute-trends` — GitHub raw URLs change; find current path from the web page.

---

## References

- `references/classic-compression-paths.md` — Verified working download paths for classic compression papers (Shannon, LZ family, JPEG, HEVC, rsync, VCDIFF). Hard-won during a live debugging session; covers bad URLs, working alternatives, and arXiv IDs for papers that Sci-Hub can't serve.
- `references/exponential-growth-papers.md` — Curated list of ~25 papers and data sources with real quantitative evidence of exponential/hockey-stick growth across computing, genomics, energy, internet traffic, and scientific knowledge production.
- `references/agentic-ads-research.md` — Quick bank for scientific work on AI/agentic advertising: LLM ad authoring, personalized persuasion, RL bidding/budget pacing, incrementality/attribution, and Google/Meta/LinkedIn/Reddit platform delivery audits.
- `references/agent-benchmark-eval-research.md` — Paper bank and experimental patterns for agent benchmark/harness evaluation: Terminal-Bench, SWE-agent, tool-use loops, prompt/context sensitivity, model tendency tests, and Droid-style same-model/different-harness claim checks.
- `references/knowledge-placement.md` — Max-specific placement rules for paper/report drops in `/Users/max/know`, including voice-to-text `K-N-O-W` handling and subject-folder categorization.
- `references/dataset-paths.md` — Verified working download paths for OWID, NHGRI, NREL, and Epoch AI datasets used in growth research.
