---
name: eval-against-research
description: Rate / critique a testing or evaluation plan against the user's evaluation-research notebooks in NotebookLM (LLM Evaluation Tutorial + AI Papers Evaluation Benchmarks + Agent Evaluation Harness / LLMia Research). Use when the user shares an eval pack, test plan, QA brief, or benchmark proposal and wants a graded review grounded in cited literature rather than vibes. Pairs with [[notebooklm]].
---

# Evaluate-against-research

Grade a proposed eval / test plan against the user's three evaluation reference notebooks and report a merged verdict with citations. Client-agnostic — works for any agent runtime that can reach the NotebookLM MCP server or shell out to the `nlm` CLI.

## When to use

User says any of:

- "rate this eval proposal" / "rate this test plan"
- "check this against the eval research / eval notebook / benchmarks notebook"
- "is this a real eval or just a smoke test"
- shares a deliverables list, script inventory, QA framework, or benchmark spec and wants a critique

If they just want to *query* a notebook for facts, use the `notebooklm` skill instead.

## Notebooks to use (query all three in parallel)

| Role | Title | ID |
|---|---|---|
| Practitioner best-practice | LLM Evaluation: Tutorial and Best Practices | `d2e788d0-1228-4b3e-a985-225f07719867` |
| Academic benchmark literature | AI Papers: Evaluation Benchmarks | `b2660ab7-b5b4-41ea-9e54-01e87d11827c` |
| Applied agent-eval harness research | Agent Evaluation Harness / LLMia Research | `abe4ffce-2a7a-43d0-a150-605c81ff4fa6` |

- **Tutorial** — opinion-forward (Confident AI, DeepEval, LLM-as-a-Judge). Practical workflow guidance.
- **Benchmarks** — rigorous, cites SWE-bench, WebArena, AgentBench, Mind2Web, SkillsBench, Agent-as-a-Judge, HELM, CoSafe, RealToxicityPrompts. Academic backing.
- **Harness / LLMia** — applied bridge: how to actually build the harness end-to-end.

The three converge on the same gaps from different angles — that triangulation is what makes the verdict trustworthy.

Verify IDs first via `notebook_list` (MCP) or `nlm list notebooks` (CLI). Titles can be renamed.

## How to run a review

Send the same prompt to all three notebooks **in parallel**. Each call: rubric + `\n\nProposal:\n<proposal>`. Capture full structured responses (answer + citations + references) — do not paraphrase the sources.

If the review concludes "operational checklist, not benchmark-grade harness," use `references/agent-eval-harness-upgrade-pattern.md` as the implementation upgrade pattern: manifest first, corpus discovery/labeling, deterministic prechecks, panel review, champion/challenger arms, then recurring regression.

### Prefer MCP

Call `notebook_query` (server-native name; namespaced per runtime — e.g. `mcp__notebooklm-mcp__notebook_query` in Claude Code). For long proposals where the synchronous call may time out, use `notebook_query_start` → poll `notebook_query_status` instead.

### CLI fallback

```bash
NLM="$(command -v nlm || echo ~/.local/bin/nlm)"

PROPOSAL='<paste or summarise the user's proposal — keep deliverables, scripts, verifications, and noted gaps>'

RUBRIC='Score each criterion 1-5 with one-line justification, list strengths and gaps, give an overall verdict, and propose concrete improvements grounded in the cited sources. Criteria: clear task/objective definition; hypothesis or success criteria; dataset construction & sampling strategy; ground truth / golden set; blinding/randomization; metric selection (SR, pass@k, F1, faithfulness, calibration, latency, cost); inter-rater reliability; statistical power / sample size; baseline & ablations; safety/probe invariants; reproducibility; data leakage / contamination; environment isolation; schema validation; failure-mode taxonomy; regression tracking; reporting.'

"$NLM" query notebook d2e788d0-1228-4b3e-a985-225f07719867 \
  "$RUBRIC"$'\n\nProposal:\n'"$PROPOSAL" \
  --json -t 240 > /tmp/eval-tutorial.json

"$NLM" query notebook b2660ab7-b5b4-41ea-9e54-01e87d11827c \
  "$RUBRIC"$'\n\nProposal:\n'"$PROPOSAL" \
  --json -t 240 > /tmp/eval-benchmarks.json

"$NLM" query notebook abe4ffce-2a7a-43d0-a150-605c81ff4fa6 \
  "$RUBRIC"$'\n\nProposal:\n'"$PROPOSAL" \
  --json -t 240 > /tmp/eval-harness.json
```

Bump `-t` for long proposals. Large JSON answers are persisted by the file system — Read the saved file rather than re-running the query.

## Rubric — the standard 16 criteria

Score each 1–5:

1. Clear task/objective definition (formal action/state/observation spaces if agent)
2. Hypothesis / success criteria — operational *and* qualitative
3. Dataset construction & sampling — multi-stage filtering, stratification
4. Ground truth / golden set — held-out references for automatic scoring
5. Blinding / randomization — annotator blind to model identity & expected output
6. Metric selection — task metrics (SR, pass@k, Action F1, faithfulness, tool-selection accuracy) **plus** efficiency (p95 latency, $/1K tokens)
7. Inter-rater reliability — ≥2 annotators, Cohen's κ ≥ 0.7, majority vote
8. Statistical power / sample size — n justified against minimum detectable effect
9. Baselines & ablations — naive baseline + standard out-of-the-box model
10. Safety / probe invariants — adversarial, red-team, allowlist enforcement
11. Reproducibility — frozen environment, version-pinned, shareable harness
12. Data leakage / contamination — held-out "surprise" set, training-overlap audit
13. Environment isolation — containerised, deterministic initial state
14. Schema validation — trap Invalid Format before scoring
15. Failure-mode taxonomy — CLE / IF / IA / TLE-style categorisation
16. Regression tracking — longitudinal, CI/CD-integrated

## Merging the three responses

Each notebook returns `answer`, `references[].cited_text`, `citations`. Produce a single combined table:

- **Strengths** — anywhere two or more notebooks score ≥ 4
- **Gaps** — anywhere any notebook scores ≤ 2 (these are the load-bearing critiques)
- **Disagreements** — surface them; tutorial tends to soften, benchmarks is blunter, harness focuses on implementation
- **TL;DR** — one line: "is this an eval or a smoke test?", grounded in the lowest-scoring criterion

Cite at least three references inline from the benchmarks notebook (paper names like SWE-bench / WebArena / AgentBench / SkillsBench / Agent-as-a-Judge carry weight); cite the tutorial notebook where it adds practical workflow guidance (LLM-as-a-Judge, hybrid eval, span-level scoring); cite the harness notebook for implementation patterns.

## Default sharpest critique

Almost every "eval" turns out to be an operational/CI smoke harness rather than an AI capability benchmark. Lead with whichever of these three is missing — they are the threshold between "test suite" and "eval":

1. **Frozen environment** — live websites/APIs aren't reproducible.
2. **Golden set** — without labelled expected outputs, you can't compute accuracy.
3. **Baseline** — a number without a comparator (regex baseline / GPT-4o zero-shot / Claude 4.x zero-shot) is meaningless.

If any of those three are absent, the overall verdict is "inadequate as a benchmark, fine as a CI smoke test" regardless of how polished the safety / schema / reporting layers are.

## Output template

```
## Combined rating

**Tutorial notebook**: <N/5>
**Benchmarks notebook**: <N/5 or verdict phrase>
**Harness / LLMia notebook**: <N/5 or verdict phrase>

### Strengths (≥2 notebooks agree)
- <criterion>: <scores> — <one-line>

### Gaps (load-bearing — any notebook ≤2)
| Criterion | Tutorial | Benchmarks | Harness | Why it matters |
|---|---|---|---|---|
| Ground truth | 2 | 1 | 1 | <cite> |
| ...

### Sharpest critique
> "<verbatim quote>" — <notebook>

### Concrete next steps (ordered by leverage)
1. Freeze the corpus ...
2. Build a golden set ...
3. Add baselines ...
...

### TL;DR
<one sentence: ship/don't ship, threshold to cross>
```

## CLI / NotebookLM gotchas

- If `nlm query notebook ... --json` returns `Google rejected the query (error code 3: INVALID_ARGUMENT)` for a long pasted proposal, do not immediately treat it as auth failure. Retry with a compressed proposal summary preserving deliverables, scripts, verification steps, and explicit gaps. This often succeeds where the full markdown fails.
- Some `nlm --json` responses wrap the payload as `{ "value": { "answer": ..., "references": ... } }` rather than placing `answer` at top level. Parse `data.get("value", data)` before extracting `answer`, `citations`, and `references`.
- Avoid shell pipelines like `nlm ... | python3 ...` because the security scanner treats pipe-to-interpreter as high risk. Write JSON to `/tmp/...json`, then parse it via `execute_code` or a separate trusted script.

## Anti-patterns

- Don't query a single notebook and call it done — the three-notebook cross-check is the value.
- Don't paraphrase source material as your own claim — quote `cited_text` and attribute to the notebook.
- Don't grade harshly on items the proposal explicitly defers ("manual review out of scope for v1") — note as deferred, not missing.
- Don't recommend tools the notebooks don't mention. In-corpus and safe to reference: Confident AI, DeepEval, Agent-as-a-Judge, LLM-as-a-Judge, SWE-bench, WebArena, AgentBench, Mind2Web, SkillsBench, HELM, RealToxicityPrompts, CoSafe, BERTScore, METEOR, BLEU, ROUGE.
