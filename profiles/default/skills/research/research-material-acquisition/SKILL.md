---
name: research-material-acquisition
description: "Acquire research materials across multiple formats: books (Anna's Archive), datasets (GitHub mirrors, direct hosting, academic repos), papers (sci-papers/arXiv), and web resources. Handles the format detection problem when a user asks for papers or resources — figure out whether they need a PDF book, dataset archive, speech corpus, motion capture data, or journal article, and route to the right source."
version: 1.0.0
author: hermes-agent
metadata:
  hermes:
    tags: [research, datasets, acquisition, books, motion-capture, speech-corpus]
    category: research
prerequisites:
  commands: []
  environment_variables: []
  missing_required_commands: []
---

# Research Material Acquisition

When a user asks for research materials — especially with words like "papers", "resources", "references", "corpus", "dataset", "database", "source images", "public-domain art", or "data for graphs" — first determine the **actual format** before routing to any tool.

This is the umbrella for acquiring and compiling research materials across formats: books, papers, datasets, numerical CSVs, corpora, archive material, web resources, and public-domain visual source material.

**Core rule:** Books ≠ Papers ≠ Datasets ≠ Image archives. Different formats need different acquisition paths.

## Format → Source Routing

| Format | Source | Skill/Method |
|--------|--------|--------------|
| PDF book (copyrighted academic) | Anna's Archive | annas-archive |
| PDF book (classic/public domain) | Standard Ebooks, Project Gutenberg | curl direct |
| Academic paper (arXiv preprint) | arXiv | sci-papers |
| Academic paper (paywalled) | Sci-Hub | sci-papers (fallback) |
| Dataset (motion capture) | GitHub mirrors, direct hosting | this skill |
| Dataset (speech corpus) | NIST/LDC, institutional hosting | this skill |
| Dataset (web-sourced) | archive.org, direct HTTP | this skill |
| Numerical growth CSV | canonical datasets, OWID/NHGRI/NREL/GitHub mirrors, manual compilation with sources | this skill |
| Public-domain visual art / posters / print source material | Wikimedia Commons, Europeana, Smithsonian, Library of Congress, NLA Trove, Polona | this skill |
| Illustrated art book or exhibition catalog | Anna's Archive or public-domain book sources | annas-archive + this skill |

**Decision tree:**
1. User says "papers" → clarify "books or datasets?" or infer from context (title = book, corpus/dataset name = dataset, DOI = paper)
2. If dataset: do NOT use sci-papers or annas-archive — route here instead
3. If book with known title: Anna's Archive
4. If paper with DOI/arxiv ID: sci-papers

## Dataset Acquisition Patterns

### CMU Motion Capture Database
- **Original site:** `http://mocap.cs.cmu.edu` — up but file paths broken/redirecting
- **GitHub mirror (small converted subset):** `https://github.com/keijiro/CMUMocap.git` → ~7MB FBX, 7 files (subjects 85 and 135)
- **Full original:** 2,605 sequences, estimated 5-13GB — TB-sized, not feasible to download
- **Check before downloading:** `curl -sI <test_url>` to verify site/file status

### AMASS (Archive of Motion Capture as Surface Shapes)
- **URL:** `https://amass.is.tue.mpg.de/` — requires login/registration
- **Content:** Unified 40+ hrs of SMPL motion data, >100GB estimated
- **Conclusion:** registration-required, not downloadable headlessly
- **Bib file:** `https://download.is.tue.mpg.de/amass/amass.bib` for dataset citations

### TIMIT Speech Corpus
- **Host:** NIST/LDC (Linguistic Data Consortium) — requires paid subscription
- **Free alternatives:** academic mirrors — search GitHub and archive.org
- **Conclusion:** not freely available, subscription required

### CMU Arctic Speech Database
- **Host:** `https://www.speech.cs.cmu.edu/` — appears down (0-byte responses to probing)
- **Paths tried:** `/pub/12/arctic/*.tar.gz` — all 404
- **Conclusion:** site offline, no free mirror known
- **Search:** check archive.org and GitHub mirrors

### Fitts' Law (1954) — Classic Journal Paper
- **DOI:** `10.1037/h0055392` (Journal of Experimental Psychology, 1954)
- **Not on arXiv** — predates preprint culture
- **Sci-Hub paths tried:** sci-hub.se, sci-hub.st, sci-hub.usualwant.com, sci-hub.im — all returning 0 bytes
- **Fallback:** university-hosted copies, citation network searches
- **Formula:** `T = a + b * log2(D/W + 1)` — widely cited, can be sourced from secondary summaries

## Numerical Growth Dataset Compilation

Use this subsection when the user asks for “data for line graphs,” “50 scientific papers with data,” “exponential growth trends,” “hockey-stick datasets,” or CSVs documenting compounding change. Prefer real year/value/source rows over theoretical papers.

High-value non-environmental domains:

- Computing/hardware: genome sequencing cost, Moore's law transistor counts, DRAM cost per GB, CPU clocks, FLOPs/$, HDD/NAND density, TOP500 supercomputing.
- AI/internet: AI training compute, global IP traffic, internet user growth.
- Energy/biotech/knowledge: solar PV cost, wind capacity, solar cell efficiency, oligo/CRISPR synthesis cost, scientific papers/year, global data created, Bitcoin hashrate, robot density.

When APIs or hosted datasets are unavailable, compile well-established canonical values into CSV with clean headers: `Year`, numeric value, and `source`. Dramatic graph candidates include genome sequencing cost, AI training compute, DRAM cost, and Bitcoin hashrate.

See `references/exponential-growth-datasets.md` for a condensed source list and path notes.

## Public-Domain Visual Art and Image Source Material

Use this subsection when the user wants art/image source material for t-shirts, posters, prints, moodboards, or visual research.

Best sources:

- Wikimedia Commons categories for propaganda posters, vintage advertising, public-domain art, and photographs.
- Europeana for European cultural heritage with lighter rate limits.
- Smithsonian Open Access for CC0 art/photography/design.
- Library of Congress for historical photos/posters/prints.
- NLA Trove for Australian and Asian material.
- Polona for Polish and Slavic material.
- Anna's Archive for illustrated books, exhibition catalogs, monographs, and plate books.

For batch Wikimedia work, avoid rapid downloads: it can trigger `HTTP 429 Too Many Requests` for hours. Space requests 15–20 seconds apart or use a cron job for large batches. Prefer Europeana/NLA/Smithsonian when Wikimedia is throttled.

Copyright triage: prefer public domain, CC0, CC-BY, and old anonymous/government-produced material. Avoid living artists, recent photos, trademarks/trade dress, and all-rights-reserved material. Keep selections lean when disk space is constrained.

See `references/visual-art-sourcing.md` for source-specific tactics, category names, and rate-limit notes.

## Dataset Size Triage

Before downloading any dataset:
1. Check `Content-Length` header on a sample file: `curl -sI --max-time 15 <url>`
2. Multiply by total file count to estimate total size
3. **Rule:** if >20GB estimated, ask user before downloading
4. **Rule:** if TB-sized, skip unless user explicitly confirms

## Headless Dataset Download Pattern

```bash
# Check if file exists + size before downloading
curl -sI --max-time 15 "https://example.com/dataset/file.zip"

# Download with output
curl -L -o output.zip "https://example.com/dataset/file.zip"

# GitHub repo: shallow clone to save space/time
git clone --depth 1 https://github.com/user/repo.git
```

## Verification After Download

```python
import os
dest = "/path/to/downloads"
for f in os.listdir(dest):
    fp = os.path.join(dest, f)
    sz = os.path.getsize(fp)
    print(f"{f}: {sz//1024//1024}MB")
    if sz < 1000:  # bytes, suspiciously small for a dataset
        print(f"  WARNING: {f} is suspiciously small ({sz} bytes) — may be HTML error page")
```

## Books via Anna's Archive — Quick Reminder

- Check counter: `~/.config/z9t/annas_downloads.json` (50/day limit)
- Prefer hashes with format labels (PDF > EPUB > no-format)
- If download fails, retry same hash once, then search for Book 2/3
- 2 downloads + 60s sleep to avoid 429s
- Verify file on disk, not exit code — binary may exit 0 without writing

## Cross-Session Recovery

If session dies mid-download:
- **Anna's books:** counter at `~/.config/z9t/annas_downloads.json`, batch hashes at `~/.config/z9t/batch_*.json`
- **Datasets:** manual reconciliation — check `ls <dest>` and diff against plan
- **Recovery is always manual** for datasets since no batch manifest exists

## Signal to Agent

This skill activates when the user says things like:
- "grab these papers" but means books or datasets
- "download the CMU database" or "get me the TIMIT corpus"
- "I need references on Fitts' Law" (academic formula, not a paper)
- "pull the AMASS dataset"

The key lesson from this session: **datasets are not books and cannot be acquired via Anna's or sci-papers**. They need direct HTTP or GitHub cloning, have their own size/triage logic, and may be TB-scale requiring explicit user confirmation before fetching.