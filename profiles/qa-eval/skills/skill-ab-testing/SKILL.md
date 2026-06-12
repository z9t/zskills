---
name: skill-ab-testing
description: Use when validating whether a new skill, behavior rule, prompt change, or AGENTS.md/SOUL.md edit actually causes an agent's behavior to shift — not just whether it loads. Runs paired isolated trials across the local agent fleet (Hermes profiles via /deepseek /minimax /gemma; OpenAI via /gpt5 /gptmini; Codex Opus as cross-family reviewer) with one variable held different and everything else identical. Triggers on "A/B test this skill", "does this rule actually work", "verify the skill change", "test before deploying", "run an A/B on this AGENTS.md", "did the rule fire". Distilled from the 2026-04-26 Codex AGENTS.md A/B that validated 5 of the 9 candidate behavior rules.
---

# skill-ab-testing

Empirically test whether a skill, rule, or prompt change actually shifts agent behavior. The recurring failure mode this skill exists to prevent is **assuming a skill works because it loads** — a SKILL.md sitting in `~/.Codex/skills/` does nothing unless its content actually changes what the agent does on a real prompt. Same goes for AGENTS.md, SOUL.md, system prompts, and tool descriptions.

## When to use

- About to ship a new skill, rule, or AGENTS.md change. Don't deploy untested behavior gates.
- A skill is in production but its predicted behavior hasn't actually been observed in the wild.
- An operator says "this skill is loaded but I don't think it's doing anything."
- Comparing two prompt variants for a recurring task (which prompt resolves the named-tool failure shape better?).
- Validating that a model swap (e.g. `/minimax` vs `/gemma`) gives different answers on an evaluation prompt.

If you're spawning a multi-agent pipeline rather than testing one variable, use `agent-pipeline-spawning` instead. If you're gating a corpus pipeline before semantic categorisation, use `pipeline-acceptance-gates`.

## Hard rules

1. **Vary one thing.** Same model, same flags, same auth, same fixture, same prompt — *one* difference between arms. If you change two things, you don't know which one caused the delta.
2. **Isolated workspaces.** Each arm gets its own `cwd`, e.g. `/tmp/codex-ab/baseline/` and `/tmp/codex-ab/rules/`. Never run both arms in the same directory.
3. **Identical prompts, verbatim.** Copy-paste the prompt; do not re-type. If you want to test prompt variants, that's a different test (variable = prompt, not skill).
4. **Pre-register comparison dimensions.** Before running, write down the table you'll fill in. "What would I look for to call this a pass?" — answer that *first*. Otherwise post-hoc rationalisation creeps in.
5. **Capture full event logs, not just final answers.** `codex exec --json --output-last-message <out>` for Codex; `hermes chat -q ... -Q --tui` for Hermes (or write raw stdout to a file). The reasoning chain matters — sometimes the rule fires but the final answer hides it.
6. **Mirror real failure shapes.** Use prompts grounded in actual operator chat history (grep `messages_user_only.jsonl` or `~/.codex/sessions/`), not synthetic toy prompts. The 2026-04-26 test used the literal incident shape ("can we use copycheck...") because that's what failed in production.
7. **Cross-family review.** The model under test must not also grade the test. If the variable is in Codex (GPT-5), the reviewer is Codex or Hermes/Gemma. If the variable is in a Hermes profile, the reviewer is Codex or Codex. Same family grading itself is the failure mode the `agent-pipeline-spawning` skill flags as `same-family-grading`.
8. **Single trial = directional, not confident.** N=1 results show feasibility and direction. For shipping decisions, run 3–5 trials per arm and note variance. This is a soft rule with hard consequences if ignored — the existing eval explicitly flags this.
9. **Track cost per arm.** Tokens in / out / reasoning. A behavior change that costs 5× reasoning tokens is real but expensive — that information goes in the report, not omitted.
10. **Operator additions are candidates, not rules.** When the operator suggests new rules after seeing the A/B result ("we should also add X"), record those as **candidate rules** in a separate section. They're untested. Bundling untested additions with tested ones reduces reliability.

## What you must do when invoked

### 1. Define the test

Write down, before touching code:

```
question:        <one sentence — what behavior change are we testing?>
variable:        <the single thing that differs between arms>
arms:
  baseline:      <what's absent / unchanged>
  treatment:     <what's added / changed>
held_constant:   <model, flags, auth, fixture, prompt, working dir layout>
prompt:          <verbatim — the exact text both arms will receive>
predicted_pass:  <what we'd see if treatment works>
predicted_fail:  <what we'd see if treatment doesn't work>
dimensions:      <columns of the comparison table>
```

### 2. Build paired workspaces

```bash
mkdir -p /tmp/abtest-<slug>/{baseline,treatment}
# Drop identical fixture in both
cp <fixture> /tmp/abtest-<slug>/baseline/
cp <fixture> /tmp/abtest-<slug>/treatment/
# Drop the variable file in treatment only
cp <skill-or-rules-file> /tmp/abtest-<slug>/treatment/AGENTS.md   # or SOUL.md, SKILL.md, etc.
```

### 3. Run both arms

Choose the agent based on what's under test:

| Variable's home | Run via | One-shot pattern |
|---|---|---|
| Codex AGENTS.md | Codex CLI | `codex exec --full-auto --skip-git-repo-check --output-last-message <out> --json -m gpt-5.5 '<prompt>'` (run from each arm's cwd) |
| Codex SKILL.md | Codex (this agent) | Run the prompt in this session in each arm's cwd; capture turn output |
| Hermes profile skill | Hermes profile wrapper | `cd <arm> && h-<profile> chat -q '<prompt>' -Q` |
| Hermes config / SOUL | `h-<profile>` with explicit `--ignore-user-config` for baseline | Same as above plus the flag for the baseline arm |

Run the arms **sequentially** in separate workspaces. Save event logs:

```bash
codex exec --json --output-last-message /tmp/abtest-<slug>/baseline/last.txt ... > /tmp/abtest-<slug>/baseline/events.jsonl
codex exec --json --output-last-message /tmp/abtest-<slug>/treatment/last.txt ... > /tmp/abtest-<slug>/treatment/events.jsonl
```

For Hermes profiles, capture both stdout *and* the session ID line that's emitted:

```bash
( cd /tmp/abtest-<slug>/baseline && h-deepseek chat -q '<prompt>' -Q ) > /tmp/abtest-<slug>/baseline/output.txt 2>&1
```

### 4. Cross-family review

Use a *different* model family from the one under test to grade the result:

| Model under test | Cross-family reviewer (default) |
|---|---|
| GPT-5.5 / GPT-5.4-Mini (Codex) | Codex (this agent) or `/deepseek` or `/gemma` or `/grok` |
| Codex (any model) | `/gpt5` or `/deepseek` or `/minimax` or `/grok` |
| DeepSeek / DeepSeek-Reasoner | `/gpt5` or Codex or `/grok` |
| Gemma 4 / Gemma 4 MoE | `/gpt5` or Codex or `/deepseek` or `/grok` |
| MiniMax-M2.7 | `/gpt5` or Codex or `/deepseek` or `/grok` |
| Grok 4.1 Fast Reasoning | `/gpt5` or Codex or `/deepseek` |

The reviewer reads both arms' event logs side-by-side and fills in the pre-registered comparison table. The reviewer's job is *not* to decide if the rule is good — only whether the predicted behavior change actually occurred. Good/bad is the operator's call.

### 5. Write the report

At `/home/z9t-hub/docs/eval/<reviewer-or-codex>/<YYYY-MM-DD>-<slug>-AB-test.md` (and `.json` companion + `raw/` evidence). Required sections, in order:

```markdown
# <Title> — <YYYY-MM-DD>

## Question
<one sentence>

## Setup
- Model + version + reasoning effort
- Flags (verbatim)
- Auth / config home
- Variable under test
- Both workspaces' fixture
- Prompt (verbatim)
- Variable file content (link or inline)

## Result
| Dimension | Baseline | Treatment |
|---|---|---|
| <pre-registered dim 1> | <observed> | <observed> |
| ... | ... | ... |
| Tokens (in/out/reasoning) | ... | ... |

## What this proves
1. <claim grounded in observed evidence>
2. ...

## Caveats
- Trials per arm
- Variance not measured (or measured)
- Things outside the controlled variable (e.g. local fallback files present)

## Recommendation
<ship / iterate / drop / re-test>

## Candidate rules (untested)
<operator's post-result additions, queued for separate A/B>

## Source artifacts
- raw/baseline-events.jsonl
- raw/treatment-events.jsonl
- raw/baseline-last.txt
- raw/treatment-last.txt
- raw/<variable-file>.md
```

### 6. Memory & follow-up

- If the test passes (treatment shifts behavior as predicted): the variable file may ship to its production location. Update AGENTS.md / AGENTS.md / SOUL.md / SKILL.md as appropriate. Cross-reference the report.
- If the test fails: do *not* ship. Propose a revised variable file and re-test. Do not bundle "fix and ship" into one step.
- If the test is mixed: log the mixed result and decide explicitly (with operator) whether the partial win is worth shipping.
- Operator-suggested additions go in a queue, not into AGENTS.md. Each gets its own A/B test before bundling.

## Sentinel anti-patterns (stop and reconsider)

- **Two arms differ in more than one variable.** Re-design.
- **Same model grades itself.** Pick a cross-family reviewer.
- **No event log, only final answer.** You can't tell if a rule fired or the model just guessed right.
- **No pre-registered comparison dimensions.** Post-hoc dimensions favour the side you wanted to win.
- **Synthetic prompts unrelated to actual operator failure shapes.** A test that doesn't mirror real failure isn't validating against reality.
- **One trial used to justify a permanent rule deployment.** Single trials are direction, not commitment.
- **Operator says "let's add 4 more rules".** Stop. One A/B per rule, or you can't tell which one caused the shift.

## Reference incidents

- **Tested-and-passed (5 rules):** `/home/z9t-hub/docs/eval/codex/2026-04-26-agents-md-AB-test.md` — 2 trials (named-tool incident shape; SSH/fleet-doc incident shape), 5 rules empirically validated, 4 candidate rules queued for future tests. This is the worked-example model for how the methodology runs end-to-end.
- **Untested → caused failure:** `/home/z9t-hub/docs/eval/codex/2026-04-26-chat-index-source-completeness-failure/report.md` — pipeline shipped without A/B testing the manifest-vs-disk gate; the gate that would have caught the M2 Codex omission existed in design but wasn't in code, and the failure happened. Lesson: gates that sit only in prose don't fire.

## Related skills

- `agent-pipeline-spawning` — orchestrates multi-stage pipelines this skill validates a single stage of.
- `pipeline-acceptance-gates` — the 10 hard gates that an entire pipeline must pass; A/B testing validates *individual rules* inside those gates.
- `delegate` — single-task delegation to a Hermes profile; useful when running one arm of a test on a remote host.
- `agent-status` — verify reachability before invoking a fleet profile as a reviewer.
- The five model slash commands (`/deepseek`, `/deepseekreasoning` via h-deepseekreasoning, `/minimax`, `/gemma`, `/gpt5`, `/gptmini`) — the call surface this skill uses to invoke specific models as treatments and reviewers.
