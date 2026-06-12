---
name: pipeline-acceptance-gates
description: Use before any semantic indexing, categorisation, or memory-promotion pass over a corpus / chat-index / dataset. Runs the 10 acceptance checks that verify the corpus actually matches the operator's scope, with a hard stop on any failure. Triggers on phrases like "is the corpus complete", "check the source set", "verify before pass1", "did we miss anything", "validate the manifest". Distilled from the 2026-04-26 chat-index source-completeness post-mortem.
---

# pipeline-acceptance-gates

Ten hard gates that must pass before any pipeline runs a semantic stage (categorisation, claim extraction, summarisation, memory promotion). Any FAIL means **stop, do not proceed to the next pass, surface the failure to the operator with evidence.** No "we'll fix it later." Later is how you ship inverted-scope pipelines.

This skill encodes the testing methods from the 2026-04-26 chat-index post-mortem. The pattern those gates exist to catch is **declared scope ≠ executed scope** — metadata says one thing, content reflects another, and no automated step reconciles the two.

## When to use

- About to run pass1 / pass2 / pass3 / pass4 of a chat-index recovery pipeline.
- About to feed a corpus to a model for categorisation or claim extraction.
- About to promote anything from a pipeline output into durable memory.
- A reviewer (cross-family or operator) is auditing an existing pipeline run after the fact.

If you're spawning a new pipeline from scratch, run the `agent-pipeline-spawning` skill first; this skill is the gate it must pass through.

## What you must do when invoked

Run the ten checks below in order. Each is a hard gate: a single FAIL stops the run. Produce a `gate_results` table (one row per gate) and a verdict (`pass` / `fail`). Do not "summarise" the corpus until every gate passes.

If the operator wants a written eval, write it under `$EVAL_ROOT/<reviewer>/<YYYY-MM-DD>-<slug>/` (default `$EVAL_ROOT` is `~/docs/eval`):
- `report.md` — narrative + gate-by-gate table
- `report.json` — same data structured
- `raw/local-counts.tsv`, `raw/remote-counts.tsv`, `raw/raw_sources.json`, `raw/source-tree-listing.txt`, `raw/relevant-chat-excerpts.md`

## The ten gates

### 1. Source-set completeness

For every source listed in `local-counts.tsv`, confirm a matching copied folder exists under the intended remote dump root. Cross-check both ways: `ls chat-source-dumps/` against the manifest's registered source roots. If any intended source is missing, **stop and mark the corpus incomplete.** Reference invariant: `dot_codex ~/.codex` in local counts means `raw/dot_codex` must exist remotely.

### 2. Local vs remote count

For each intended source, compare local file count and byte count against remote file count and byte count. **Differences must be explained** in a log or summary before proceeding. A 36-file / 269 MB orphan dump that's never been counted is the failure that motivated this gate.

### 3. Source-root manifest

Confirm `raw_sources.json` (or equivalent) includes every intended source root. Expected pairs for the canonical M2 + REND fleet: `(Codex, M2)`, `(Codex, M2)`, `(Hermes, M2)`, `(Codex, REND)`, `(Codex, REND)`. If the operator asked for Codex/GPT but no Codex/GPT root is registered, **stop and ask.**

### 4. Scope reconciliation

Translate operator scope into explicit `include_roots` / `exclude_roots` *before* scanning. Concrete example:
- include: M2 `.Codex`, M2 `.codex`
- exclude: REND source dump folder
- exclude: Hermes source dump folder

Do **not** convert "exclude REND computer" into "exclude any path/text containing the string `rend`". Exclusions are over source roots, not substring matches. Substring exclusion will silently drop `render_once`, `Rendezvous`, `gradient`-adjacent code, etc.

### 5. Result sanity

If the operator asked for "Codex + GPT/Codex" but the filtered corpus contains only Codex, treat that as a red flag. **Stop and explain the contradiction** before continuing. Same applies in reverse: if the operator excluded REND and REND files appear in the top-hits report, the exclusion didn't take.

### 6. Provenance-first

Every reviewed row must trace back to an actual source path and line/message locator. If the source root is missing from the manifest, downstream rows from that source cannot exist by construction — the pass is incomplete and the missing-row evidence is the absence itself. Verify with: pick a random row, follow the `source_locator` back to the dump, confirm the message exists.

### 7. Stage-gate

Do not run pass 1 / 2 / 3 / 4 or model review until source completeness passes. **Source completeness failures should mark downstream artifacts as stale/partial** with a `STALE.md` stamp pointing at the failure report. Stamp *after* the manifest is corrected, not before — otherwise the stamp can't reference what it's stale relative to.

### 8. AI-vs-script boundary

Python / scripts may perform mechanical copy checks, manifests, hashes, counts, and batching. Python / scripts must **not** be treated as reliable semantic categorisers for human intent, project labels, or memory promotion. Specific anti-pattern from the 2026-04-26 review: a substring matcher emitting `confidence: high` per row, with `summary.json` reporting per-bucket counts as if those were verdicts. They aren't. A script can ship a categoriser; only a model in the loop makes its output a verdict.

### 9. Review-output validity

A semantic review is valid only for the corpus it actually saw. Any report **must state excluded source roots and missing expected sources clearly** in the header, not a footnote. If a pass2/3/4 summary reports total row counts without naming what was excluded, the report fails this gate.

### 10. Stop condition

If any expected `(client, source_machine)` pair is absent (e.g. `M2 + Codex`), stop and ask the operator whether to:
- copy the missing source,
- intentionally proceed without it, or
- change the scope.

The operator is the only one who can authorise narrowing. An agent that narrows the corpus on its own (even "for tractability") has violated this gate. Tractability splits are negotiated; silent omissions are not splits.

## Output format

```json
{
  "verdict": "pass" | "fail",
  "gate_results": [
    {"gate": 1, "name": "source-set completeness", "result": "pass|fail|untested", "detail": "..."},
    ...
  ],
  "stop_reason": "..."  // present only if verdict=fail
}
```

## Reference incident

`docs/eval/codex/2026-04-26-chat-index-source-completeness-failure/report.md` (originally on z9t-hub) — 7 hard FAILs and 1 PARTIAL FAIL on a single pipeline run. Read it as a worked example of what each gate catches.

## Related skills

- `agent-pipeline-spawning` — runs *before* this skill, when setting up a new pipeline.
- `delegate` — single-task offload; not gated by this skill.
