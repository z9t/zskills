---
name: parser-output-differ
description: Deterministic checks for comparing raw agent session files with parsed JSON/JSONL outputs. Use when validating session parsers, finding missing/duplicated messages, checking role/timestamp fidelity, or preparing QA evidence for KnowAll/session ingestion.
---

# Parser Output Differ

Use scripts before semantic judgment. Scripts find mechanical discrepancies; the reviewer decides what they mean.

## Main script

Use `scripts/session_jsonl_diff.py` for JSONL-style raw and parsed files.

Basic usage:

```sh
python scripts/session_jsonl_diff.py --raw RAW.jsonl --parsed PARSED.jsonl
python scripts/session_jsonl_diff.py --raw-dir raw_sessions --parsed-dir parsed_sessions --sample 10
```

The script reports:

- record counts
- role counts
- earliest/latest timestamps
- duplicate ids
- missing ids when both sides expose ids
- parse errors
- sampled row locators

## Review procedure

1. Run the script on a small known-good fixture.
2. Run it on random samples from the target batch.
3. For discrepancies, open raw and parsed records manually.
4. Feed discrepancies into `knowall-session-ingest-qa` or `qa-eval-kanban-gate` findings.

## Hard blockers

- parsed output has more semantic messages than raw without an explained merge/split rule
- user/assistant roles are inverted
- final user or assistant message is missing
- timestamps are absent or reordered without declared normalisation
- parser silently drops files with no error log

## Output expectation

Do not say “parser looks good” from summary counts alone. Always include sampled source locators and at least one raw-vs-parsed spot check.
