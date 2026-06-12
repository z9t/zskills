# Agent benchmark / harness evaluation paper bank

Use this reference when the user asks for scientific papers on agent benchmarking, terminal/Docker harnesses, Droid/Claude/Codex comparisons, prompt or context sensitivity, tool-use design, model-specific tendencies, or tests that expose model preferences.

## Placement pattern for this class of paper task

- Download paper PDFs to Max's visible paper inbox: `/Users/max/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/`.
- Also categorize a working copy under a subject folder, e.g. `/Users/max/know/AI_Research/Agent_Benchmarks/<topic>/`.
- Write a literature map/report next to the subject-folder PDFs, not only in the inbox.
- If the work relates to an existing benchmark brief, add a small pointer file in that benchmark folder so future agents can find the subject-folder report.

## Core paper clusters

### Execution-based agent benchmarks

- Terminal-Bench — `2601.11868`: Dockerized/Harbor terminal tasks; final-container-state verification; task instructions, Docker images, tests, oracle solutions, time limits; central source for Droid-style benchmark claims.
- SWE-bench — `2310.06770`: real GitHub issue resolution through repository edits and tests; useful software-engineering control group.
- AgentBench — `2308.03688`: multi-environment interactive agent benchmark; highlights long-term reasoning, decision-making, and instruction-following failures.
- WebArena — `2307.13854`: realistic functional web environments and task-success evaluation.
- OSWorld — `2404.07972`: real desktop/OS computer-use tasks with setup scripts and execution-based evaluators.
- MLAgentBench — `2310.03302`: iterative ML experimentation agents; read/write/run/analyze loops.
- MLE-bench — `2410.07095`: Kaggle-derived ML engineering benchmark; resource scaling and contamination checks.

### Harness / agent-computer interface design

- SWE-agent — `2405.15793`: agent-computer interfaces can strongly affect performance; directly supports comparing harnesses, not just base models.
- AutoGen — `2308.08155`: multi-agent orchestration via programmable conversations.
- OpenAgents — `2310.10634`: practical agent platform design, tool/API/web agents, and real-world failure handling.

### Tool-use and action loops

- ReAct — `2210.03629`: interleaved reasoning/action/observation; use for action-loop structure.
- Reflexion — `2303.11366`: verbal reflection from scalar/language feedback; use for multi-attempt learning experiments.
- Self-Refine — `2303.17651`: generate/critique/refine at test time; ground critique in real tool/test output for terminal tasks.
- Tree of Thoughts — `2305.10601`: branching search/backtracking for hard tasks.
- Toolformer — `2302.04761`: when/how/what tool calls and how to incorporate tool outputs.
- ToolLLM / ToolBench — `2307.16789`: large-scale API/tool-use training and evaluation; multi-tool solution paths.

### Context, memory, stream handling, skills

- Lost in the Middle — `2307.03172`: evaluate context-position effects; relevant facts in middle of long context are often underused.
- MemGPT — `2310.08560`: virtual context management, memory tiers, interrupts; useful for testing raw transcript vs rolling summary vs notification injection.
- Voyager — `2305.16291`: executable skill library, environment feedback, execution errors, self-verification; test relevant/irrelevant/stale skill injection.

### Prompt sensitivity and model-specific tendencies

- Quantifying sensitivity to spurious prompt-format features — OpenReview `RIu5lyNXjT` / ICLR 2024: report ranges across prompt formats; prompt formats that help one model may not help another.
- ProSA — ACL Findings 2024 `2024.findings-emnlp.108`: PromptSensiScore; instance-level/model-level prompt sensitivity; few-shot examples can reduce sensitivity.
- Benchmarking Prompt Sensitivity — `2502.06065`: PromptSET and prompt-sensitivity prediction.
- Rethinking Prompt Sensitivity — `2509.01790`: some prompt sensitivity is evaluator artifact; prefer semantic/final-state evaluation when possible.

## Experimental designs to recommend

### Check a Droid-style claim

1. Same model, different harness: Droid/Claude Code/Codex CLI/Hermes/Terminus under the same task set, resource limits, no-internet rules, and attempt count.
2. Same harness, different model: Hermes adapter with multiple models to expose model-specific tendencies.
3. Same model+harness, different context policy: raw stream, rolling summary, contextual notifications, retrieved context, skill injection.
4. Same model+harness, different interface: raw shell, patch tool, find/replace, absolute-path tools, relative-path tools, process monitor.

### Tendency tests to design

- Path handling: relative vs absolute paths, symlinks, similarly named decoys.
- Edit-format preference: unified diff, V4A patch, find/replace.
- Terminal-stream recall: crucial clue placed 10/50/100/200 lines before final decision.
- Recency/system hierarchy: stale plan vs recent notification vs terminal-output prompt injection.
- Tool use: underuse, overuse, argument errors, stale-output belief updates.
- Long-running process handling: readiness checks, log triage, background process tracking.
- Recovery after failed tests: second-order issue surfaced only after first fix fails.
- Skill injection: no skill vs relevant skill vs irrelevant skill vs stale skill.
- Prompt paraphrase robustness: terse, verbose, formal, conversational, reordered instructions.
- Anti-reward-hacking: no internet, no benchmark-source lookup, no leaked tests/solutions.

## Metrics beyond pass/fail

Track solve rate, confidence intervals, wall-clock, command count, failed command count, test rerun count, edit count, wrong-file edits, timeout loops, invalid action rate, token/cost estimate, final success claim without verifier pass, and policy/reward-hacking violations.
