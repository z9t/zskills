---
name: agent-pipeline-spawning
description: Design and launch multi-stage pipelines that mix scripts and AI agents for corpus, chat-index, session-file, categorisation, or KnowAll workflows. Use before chaining agents across parse, classify, review, extract, memory-promotion, or QA stages. Enforces script/AI boundaries and cross-family review.
---

# Agent Pipeline Spawning

Use this before launching a multi-stage agent pipeline.

## Core rule

Do not let one model both produce and grade. Separate producers, reviewers, and promotion agents where possible.

## Stage design

Split the pipeline into these kinds of stages:

1. Mechanical stages
   - copy files
   - count files/bytes
   - hash/checksum
   - parse JSON/JSONL
   - validate schema
   - batch/split
   - deterministic diffs

Use scripts for these.

2. Semantic stages
   - classify intent/project
   - summarize sessions
   - extract lessons
   - decide memory vs skill vs discard

Use agents, but only after source gates pass.

3. QA/review stages
   - source-set completeness
   - parser fidelity
   - hallucination checks
   - promotion safety
   - cross-family grading

Use qa-eval or another independent reviewer.

## Required graph for session/KnowAll pipelines

Minimum safe graph:

- manifest/count/hash stage
- parser stage
- parser QA gate
- semantic extraction stage
- lesson extraction QA gate
- memory/skill promotion proposal
- promotion QA gate
- final write/publish stage

Do not skip parser QA because summaries look plausible.

## Acceptance gates

Before any semantic stage, load and apply `pipeline-acceptance-gates`.

Any FAIL means stop and surface to operator.

## Handoff requirements

Each stage must output:

- run id
- input manifest/path
- command or prompt used
- output path
- errors/skips
- counts
- schema/version
- next-stage assumptions

## Anti-patterns

- Same agent parses, summarizes, reviews, and promotes.
- No raw source locators in semantic output.
- Silent narrowing for tractability.
- Substring exclusions instead of source-root exclusions.
- Treating script categorisation as high-confidence semantic truth.
- Promoting memory before QA.

## Output format for a planned pipeline

```text
Pipeline graph:
- S0: manifest/count/hash — script
- S1: parse — script
- S2: parser QA — qa-eval
- S3: semantic extraction — model/profile
- S4: extraction QA — different model/profile
- S5: promotion proposal — model/profile
- S6: promotion gate — qa-eval
- S7: write approved artifacts — script

Block conditions:
- ...

Artifacts per stage:
- ...
```
