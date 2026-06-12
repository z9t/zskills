# Knowledge Rotation for Active Project Notebooks

Session source: Max correction during project knowledge curation discussion, 2026-05-28.

## Core lesson

Curation is not accumulation. Treat active NotebookLM/QMD/context packs like a field satchel, not the museum archive.

- The archive/library should stay broad and preserve original source material.
- Active notebooks/context packs should stay small, sharp, and high-reference-value.
- Rotate sources over time: move less relevant/stale/broad material out of the active set and rotate in current, high-signal material.
- Do not delete original chats, sessions, transcripts, exports, or unknown-purpose files. Preserve them in the archive/library.

## Why this matters

The risk is not usually disk space or NotebookLM count. The risk is retrieval/reference quality:

- Overfilled notebooks can make the model less likely to retrieve, cite, or reference the right source.
- Too much broad background can bury the specific current reference.
- Duplicate and near-duplicate sources can confuse citation and answer grounding.
- A notebook that was useful during exploration can become too broad after the project matures.

## Operating pattern

When maintaining project knowledge sources, classify sources as:

- **Keep active** — compact, current, authoritative, frequently referenced.
- **Rotate in** — new high-signal docs/research that answer current gaps.
- **Rotate out** — stale, duplicative, too broad, or low-reference-value material; move to archive/library, not trash.
- **Archive only** — useful for history/provenance but too bulky/noisy for active retrieval.
- **Split notebook** — when a once-useful broad notebook now covers several mature topics and choice/retrieval would improve with tighter notebooks.

## Notebook count guidance

Do not artificially limit notebook count. More notebooks are fine when each notebook has a clear purpose.

The real constraint is choice management:

- Avoid one giant backpack notebook.
- Avoid many unlabeled or overlapping crates.
- Prefer focused notebooks with obvious names and scope boundaries.
- Use an index/report to tell agents and humans which notebook to use first.

## Research prompt for future scouts

When this topic appears, research current evidence and best practices around:

- RAG precision/recall tradeoffs
- retrieval noise from oversized corpora
- lost-in-the-middle/context degradation
- chunk/source quality vs volume
- source condensation/summarization strategies
- optimal active reference-set size
- when to split broad knowledge bases into focused collections

Report findings as practical rotation recommendations, not just more sources to add.
