# Classic Compression Papers — Download Paths

Verified working sources (May 2025). These are the hard-won URLs from active debugging sessions.

## Information Theory Foundations

### Shannon 1948 — "A Mathematical Theory of Communication"
- **URL:** `https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf`
- **Size:** ~357KB
- **Note:** Harvard hosted — stable, fast, direct PDF
- **Shannon 1959** — "Coding Theorems for a Discrete Source With a Fidelity Criterion"
  - IEEE TIT 1977 re-publication (the original 1959 paper was part of the IEEE Transactions)
  - Sci-Hub returns non-PDF content for this DOI
  - No free access found — user may have institutional access

## Data Compression

### Lempel-Ziv 1977 (LZ77)
- **DOI:** `10.1109/TIT.1977.1055714` (IEEE Transactions on Information Theory)
- **Sci-Hub:** Returns non-PDF content — download fails
- **No free URL found** — the original 1977 paper is paywalled

### Lempel-Ziv 1978 (LZ78) — "Complexity of Sequential Data"
- **arXiv ID:** `1807.08752` — the paper is indexed on arXiv
- **URL:** `https://arxiv.org/pdf/1807.08752`
- **Size:** ~3MB
- **Note:** Use arXiv for LZ78, not DOI

### Witten et al 1987 — "Arithmetic Coding for Data Compression"
- **DOI:** `10.1145/214762.214771` (Communications of the ACM)
- **ACM paywall** — no free access found
- arXiv search fails to find it
- **Fallback:** compile from knowledge if API-limited

### VCDIFF RFC 3284 (Delta Compression)
- **URL:** `https://www.rfc-editor.org/rfc/rfc3284.txt`
- **Size:** ~62KB (text version only — not the full paper)
- **Not useful** for serious study — only the RFC spec

### rsync Algorithm (Tridgell & Mackerras 1996)
- **Bad URL:** `https://openresearch-repository.anu.edu.au/items/15a1c428...` — returns HTML, not PDF
- **Working URL:** `https://gwern.net/doc/cs/algorithm/information/1996-tridgell-rsync.pdf`

## Image/Video Compression

### Wallace 1991 — "The JPEG Still Picture Compression Standard"
- **URL:** `https://www.cis.rit.edu/class/simg714/wallace.pdf`
- **Size:** ~91KB (small for a JPEG paper — verify before use)
- **Check:** `file <path>` and `head -c 4 <path>` for `%PDF` magic bytes

### Wiegand et al — HEVC Overview (2012/2013)
- **Bad URLs (all return HTML or tiny redirect pages):**
  - `https://iphome.hhi.de/wiegand/assets/pdfs/2012_12_IEEE-HEVC-Overview.pdf`
  - `https://iphome.hhi.de/wiegand/assets/pdfs/HEVC_Overview_2012.pdf`
  - `https://iphome.hhi.de/wiegand/assets/pdfs/IEEE_Transactions_on_Circuits_and_Systems_for_Video_Technology_HEVC.pdf`
  - IEEE Xplore stamp URLs also blocked
- **Working alternative:** Search for "Ohm 2013 HEVC Video Coding" on Google Scholar — the IEEE Transactions paper has multiple good sources
- **arXiv:** `https://arxiv.org/pdf/1204.4472` — related HEVC background paper

## Neural Compression

### Rao & Ballard 1999 — "Predictive Coding in the Visual Cortex"
- **URL:** `https://ni.cmu.edu/~tai/microns_papers/rao_ballard.pdf`
- **Size:** ~625KB — stable and direct

## LLM/Agent Compression (arXiv) — these all work reliably

| Paper | arXiv ID | Notes |
|-------|----------|-------|
| LLMLingua | 2310.05736 | SS citation count works |
| LongLLMLingua | 2310.06839 | SS citation count works |
| Selective Context | 2310.06201 | SS may 429 — script now auto-fallbacks |
| Scissorhands | 2305.17118 | Direct arXiv download works |
| AutoCompressors | 2305.14788 | Direct arXiv download works |
| LLMLingua-2 | 2403.12968 | Direct arXiv download works |
| Language Modeling Is Compression | 2309.10668 | DeepMind/Foundation models paper |

## Validation Checklist

Before calling a download "done":
1. Check `os.path.getsize()` > 200KB (smaller = almost certainly HTML/error page)
2. Verify magic bytes: `open(path, 'rb').read(4) == b'%PDF'`
3. HTML error pages from failed curls are common — auto-clean < 200KB files
4. arXiv PDFs arrive as `arxiv_id.pdf` (plain ID format) — these need renaming to `arxiv_id__title__cN.pdf` via `make_filename()` logic