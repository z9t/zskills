---
name: session-deep-parse
description: >
  Full-featured session telemetry enrichment using Stanza NLP. Adds named
  entity recognition, sentiment analysis, dependency triples, and coreference
  resolution to session event streams. Use when you need rich metadata from
  chat logs — who was discussed, what was the tone, what relationships were
  described.
argument-hint: "[path to events.jsonl or session data to enrich]"
---

# Session Deep Parse — Full Stanza Enrichment

## What This Does

Enriches session telemetry events (`telemetry_event.v1`) with NLP-derived
metadata using Stanford Stanza. Takes the basic session digest and adds:

- **Named entities** — persons, organisations, locations mentioned
- **Sentiment** — overall conversation tone (positive/neutral/negative)
- **Dependency triples** — subject-verb-object relationships extracted
- **Coreference chains** — pronoun resolution ("he" → "John Smith")

The basic parser (`session_files_parse.py`) is fast and regex-based — use
it for volume. This deep parser adds ML-derived metadata for richer
search, analysis, and quality assessment.

## Two Tiers

| Feature | Basic (`session_files_parse.py`) | Deep (`deep-digest`) |
|---|---|---|
| Speed | Fast (regex, sub-second) | Slower (ML models, ~1-3s per session) |
| Entities | ✗ | ✓ persons, orgs, locations |
| Sentiment | ✗ | ✓ positive/neutral/negative |
| S-V-O triples | ✗ | ✓ subject-verb-object |
| Coreference | ✗ | ✓ pronoun → entity chains |
| Dependencies | Python stdlib only | stanza, transformers, torch |

## Primary Tool: deep-digest

```
~/Code/skillmd/scripts/stanza/deep-digest
```

### Basic Usage

```bash
# Full enrichment (all features)
deep-digest -i events.jsonl -o enriched.jsonl

# NER only (faster — ~0.5s per session)
deep-digest -i events.jsonl -o out.jsonl --ner-only

# NER + sentiment
deep-digest -i events.jsonl -o out.jsonl --ner --sentiment

# Single text analysis
deep-digest -t "Mr Smith discussed the Copyright Act with the ACCC" --json
```

### Output Structure

Each event in the output JSONL gets an `enrichment` block:

```json
{
  "enrichment": {
    "source": "deep-digest",
    "features": ["ner", "sentiment", "triples", "coref"],
    "entities": {
      "persons": [["John Smith", 3], ["Jane Doe", 1]],
      "orgs": [["ACCC", 2], ["High Court", 1]],
      "locations": [["Sydney", 1]],
      "total_persons": 2, "total_orgs": 2, "total_locations": 1
    },
    "sentiment": {"sentiment": "neutral", "score": 1.2, "label": 1},
    "triples": [
      {"subject": "Mr Smith", "verb": "discussed", "object": "Act"}
    ],
    "coref": [
      {"id": 0, "representative": "Mr Smith", "chain": "Mr Smith → he → his", "count": 3}
    ],
    "elapsed_ms": 2340
  }
}
```

### Feature Flags

Choose what to enable based on your speed needs:

| Flag | What it adds | Approx speed |
|---|---|---|
| `--ner-only` | Entities only | ~0.5s/session |
| `--ner --sentiment` | Entities + tone | ~1s/session |
| `--ner --sentiment --triples` | + relationships | ~1.5s/session |
| `--ner --sentiment --triples --coref` | Full | ~2-3s/session |
| `--all` (default) | Everything | ~2-3s/session |

## Individual Feature Scripts

Each feature is also available as a standalone script in
`~/Code/skillmd/scripts/stanza/`:

```bash
ner-id "Mr Smith met Acme Corp in Sydney" --json
sentiment-id "This is excellent work" --json
dep-id --triples "John gave Mary the book" --json
coref-id "John went to the store. He bought milk." --json
```

## When to Use

**Use the basic parser (`session_files_parse.py`) when:**
- Processing large volumes quickly
- Only need session metadata (title, model, tool calls, soop flags)
- Running in resource-constrained environments
- Speed matters more than richness

**Use deep-digest when:**
- Building a searchable corpus — "find all sessions discussing the ACCC"
- Quality analysis — "are conversations about legal topics getting more negative?"
- Relationship mapping — "who discussed what with whom?"
- Auditing — "did this session mention defamatory content about a person?"
- Research — "what entities appear most in unsuccessful sessions?"

## Pipeline Integration

The basic pipeline at `~/Documents/SessionFiles/telemetry_extract/` produces
events. Deep enrichment is a post-processing step:

```bash
# 1. Basic parse (fast)
python3 -m telemetry_extract scan --provider hermes --output events.jsonl

# 2. Deep enrich (adds entities, sentiment, etc.)
deep-digest -i events.jsonl -o enriched.jsonl --all

# 3. Search enriched corpus
cat enriched.jsonl | jq 'select(.enrichment.entities.persons[] | .[0] == "John Smith")'
```

## Setup

```bash
pip install stanza transformers torch
python -c "import stanza; stanza.download('en')"
```

Models are cached at `~/Library/Caches/stanza/` (~200MB). First run
downloads any missing processor models automatically.

## Reference

- Scripts: `~/Code/skillmd/scripts/stanza/`
- Vibelaw copies: `~/Code/vibelaw/scripts/`
- Basic parser: `~/Documents/SessionFiles/telemetry_extract/session_files_parse.py`
- Telemetry spec: `~/Documents/SessionFiles/telemetry-extraction-spec.md`
- Stanza docs: https://stanfordnlp.github.io/stanza/
