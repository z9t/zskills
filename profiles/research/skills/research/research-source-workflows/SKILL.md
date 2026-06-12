---
name: research-source-workflows
description: "Use when discovering, monitoring, querying, or compiling external research sources: arXiv papers, blogs/RSS, LLM wiki knowledge bases, prediction markets, and numerical datasets."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [research, arxiv, rss, datasets, prediction-markets, knowledge-base]
    related_skills: [deep-research, sci-papers]
---

# Research Source Workflows

## Overview

Use this umbrella for repeatable research-source access and compilation: academic papers, RSS/blog monitoring, prediction-market data, local LLM wikis, and evidence-backed numerical datasets. The goal is to collect grounded sources with reproducible retrieval commands.

## When to Use

- User asks to search arXiv or retrieve academic papers.
- User asks to monitor blogs, RSS, or Atom feeds.
- User asks for Polymarket odds or prediction-market data.
- User asks to build/query an LLM wiki or markdown knowledge base.
- User asks for CSV-ready exponential-growth or hockey-stick datasets.

## arXiv

Use the free arXiv API for search and metadata; use PDF/web extraction for full text.

```bash
curl "https://export.arxiv.org/api/query?search_query=all:transformer&start=0&max_results=5&sortBy=submittedDate&sortOrder=descending"
```

Prefer arXiv IDs and canonical URLs in citations. For large literature work, pair with broader academic search tools.

## Blog/RSS Monitoring

Use `blogwatcher-cli` when the task is ongoing monitoring rather than one-off web search.

```bash
blogwatcher-cli add https://example.com/feed.xml
blogwatcher-cli scan
blogwatcher-cli unread
```

Use OPML import/export for feed lists and store persistent state in a durable data directory.

## Prediction Markets / Polymarket

Use public read-only APIs for prices, order books, and market metadata. Present probabilities with market URLs and timestamps. Warn that market prices are not calibrated truth.

Typical workflow:

1. Search markets by query.
2. Fetch active market details.
3. Parse outcomes/prices.
4. Present bid/ask/last/probability with timestamp.

## LLM Wiki / Markdown Knowledge Bases

Use for building interlinked markdown KBs from papers, docs, and notes. Preserve source links, frontmatter, and cross-links so future agents can navigate by topic.

## Agent Skill Discovery

When the user asks whether existing agent skills/plugins already cover a domain, search external skill registries and GitHub before proposing new local skill authoring. Use `references/agent-skill-discovery.md` for the durable workflow: skills.sh `/api/search`, `gh search repos`, `gh search code`, GitHub tree/content inspection, and OpenClaw-adjacent indexes. If web_search/web_extract are quota-limited, continue with these direct API routes instead of stopping.

## Exponential Growth Datasets

For requested data tables or charts:

1. Identify reputable source datasets (OWID, NHGRI, NREL, arXiv supplementary data, official repositories).
2. Download raw data or cite table extraction steps.
3. Normalize to tidy CSV: `date, metric, value, unit, source`.
4. Include provenance and caveats.

## Benchmark / Agent-Eval Dataset Inventories

When a user asks what tasks an agent benchmark or leaderboard was judged on, treat the benchmark version as a first-class source fact. Pull the official registry/leaderboard metadata, identify stable judged iterations separately from moving `head` datasets, download the task sets when possible, and produce a reproducible inventory with task IDs, categories, local paths, Docker/container metadata, and run commands. For Terminal-Bench specifically, use `references/terminal-bench.md` for the known registry URLs, version split (`terminal-bench-core@0.1.0`, `terminal-bench-core@0.1.1`, `terminal-bench@2.0`), CLI commands, and pitfalls.

## Underground / Blackhat Forum OSINT

When the user explicitly asks to include blackhat, breach-forum, cracking, malware-development, or adversarial-community sources for balance, do a direct read-only OSINT pass instead of silently substituting only reputable secondary reporting. Use legally accessible/indexed/mirrored/archive pages where possible; clearly label whether evidence came from direct thread extraction, search-index snippets, archive/mirror content, or secondary reporting. Capture forum section, thread titles, visible dates/authors, reply/view counts, tool mentions, technique pain points, and access limitations. See `references/underground-forum-osint.md` for query patterns and a reporting template.

Do not moralize or decide the requested source class is invalid. If a page is inaccessible, say what failed and move to snippets/archives/reporting. Do not log in, buy, solicit, download stolen data, retrieve malware, or interact with forum users unless the user has provided a lawful, scoped environment and the task allows it.

## Common Pitfalls
## Underground / Blackhat / Forum Source Balance

When the user explicitly asks for blackhat, underground, breach-forum, Reddit, Discord/Telegram-public, or adversarial-community sources “for balance,” **do not silently substitute only reputable secondary reporting**. First attempt direct, legal OSINT collection from publicly accessible/indexed pages, mirrors, thread indexes, cached snippets, public screenshots, forum summaries, and search-result snippets. Then clearly label provenance and access limits.

Workflow:
1. Search exact forum/domain variants plus the target term, e.g. `"Ghidra" "BreachForums"`, `site:breachforum.* Ghidra`, `"Ghidra" "crypter" "forum"`.
2. Try direct extraction of public thread indexes/pages; if full threads are gated, use visible thread titles, reply/view counts, dates, snippets, and related public mirrors as evidence.
3. Separate **direct forum evidence** from **secondary reporting**. Do not let lawful caution erase the direct-source layer the user requested.
4. Extract technique signals at a high level: tools mentioned, workflows, pain points, anti-analysis themes, exploit/malware-analysis terminology, and what practitioners complain about or adopt.
5. Avoid interacting with criminal markets, logging in, downloading stolen data/malware, buying access, or giving operational abuse instructions. State this boundary only as needed; do not lecture or imply the user asked for those things when they did not.

## Common Pitfalls

1. **Treating search snippets as sources.** Extract/read the source before citing; if only snippets/thread indexes are available, label them as snippets/index evidence.
2. **Over-sanitizing adversarial-source requests.** If the user asked for underground/forum sources, include the public/direct OSINT layer instead of replacing it with mainstream reporting.
3. **Mixing forecasts and observations.** Label market odds, projections, and measured data separately.
4. **Dropping provenance.** Every dataset row group needs a source URL or paper citation.
5. **Ignoring rate limits.** arXiv and public APIs require polite pacing.
6. **Flattening benchmark versions.** Leaderboard claims often depend on exact dataset version, package compatibility, task subset, and submission date; keep those layers separate.

## Reference Banks

- `references/ghidra-conference-research.md` — workflow and taxonomy for compiling public Ghidra conference presentations, transcripts, slides, companion tools, techniques, and watch-outs.
- `references/agent-skill-discovery.md` — workflow for finding existing external agent skills on skills.sh, GitHub, and OpenClaw-adjacent registries, including direct API fallbacks when web search/extraction is quota-limited.

## Verification Checklist

- [ ] Retrieval commands or source URLs are recorded.
- [ ] Claims cite primary or high-quality secondary sources.
- [ ] Requested source classes were actually checked; substitutions and access failures are explicit.
- [ ] Dataset transformations are reproducible.
- [ ] Time-sensitive market/feed/forum data includes timestamp or capture date when relevant.
- [ ] Limitations and uncertainty are explicit.
