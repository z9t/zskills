# Terminal-Bench / Harbor benchmark dataset inventory notes

Use this when a user asks what Terminal-Bench tasks a coding-agent leaderboard was judged on, whether the tasks are Dockerized, or whether they can be recreated locally.

## Stable judged iterations found

Terminal-Bench has multiple dataset/leaderboard layers. Do not collapse them into one benchmark:

1. `terminal-bench-core@0.1.0`
   - Launch task set.
   - Registry reports 71 task IDs.
   - Compatible with older `terminal-bench` package versions `>=0.2.1,<0.2.4`.
   - Download with an older CLI, e.g.:
     ```bash
     uvx 'terminal-bench==0.2.3' datasets download \
       -n terminal-bench-core \
       -v 0.1.0 \
       --output-dir /tmp/tbench/tb-core-0.1.0 \
       --overwrite
     ```

2. `terminal-bench-core@0.1.1` / Terminal-Bench 1.0 leaderboard
   - Patched launch task set.
   - Registry reports 80 task IDs.
   - This is the version behind early Droid-vs-Claude-Code-vs-Codex Terminal-Bench claims.
   - Download with current CLI:
     ```bash
     uvx terminal-bench datasets download \
       -d terminal-bench-core==0.1.1 \
       --output-dir /tmp/tbench/tb-core-0.1.1 \
       --overwrite
     ```

3. `terminal-bench@2.0` / Terminal-Bench 2.0 leaderboard
   - Harbor-format benchmark.
   - 89 tasks.
   - Download with Harbor:
     ```bash
     uvx harbor download terminal-bench@2.0 \
       -o /tmp/tbench \
       --overwrite \
       --export
     ```

`terminal-bench-core@head` is a moving pre-release dataset, not the same as a stable leaderboard iteration. Treat it as exploratory unless the user explicitly asks for latest/head.

## Authoritative sources

- Terminal-Bench docs: `https://www.tbench.ai/docs`
- Terminal-Bench 1.0 leaderboard: `https://www.tbench.ai/leaderboard/terminal-bench/1.0`
- Terminal-Bench 2.0 leaderboard: `https://www.tbench.ai/leaderboard/terminal-bench/2.0`
- Terminal-Bench registry JSON: `https://raw.githubusercontent.com/laude-institute/terminal-bench/main/registry.json`
- Harbor docs: `https://www.harborframework.com/docs/datasets`
- Harbor leaderboard submissions dataset: `https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard`

## Local run patterns

Before promising a successful local run, check Docker availability. Terminal-Bench tasks are Dockerized/container tasks, so task execution requires Docker or a compatible runtime.

Terminal-Bench 1.0 smoke test:
```bash
uvx terminal-bench run \
  --dataset terminal-bench-core==0.1.1 \
  --agent oracle \
  --task-id path-tracing
```

Terminal-Bench 1.0 agent/model run:
```bash
uvx terminal-bench run \
  --dataset terminal-bench-core==0.1.1 \
  --agent terminus \
  --model anthropic/claude-sonnet-4-20250514 \
  --task-id path-tracing
```

Terminal-Bench 0.1.0 with compatible old package:
```bash
uvx 'terminal-bench==0.2.3' run \
  --dataset terminal-bench-core==0.1.0 \
  --agent oracle \
  --task-id path-tracing
```

Harbor 2.0 published dataset run:
```bash
uvx harbor run \
  -d terminal-bench@2.0 \
  -a "agent" \
  -m "model" \
  -k 5
```

Harbor 2.0 local dataset run:
```bash
uvx harbor run \
  -p /tmp/tbench/terminal-bench \
  -a "agent" \
  -m "model"
```

## Inventory workflow

To create a reproducible task inventory:

1. Fetch `registry.json` and read the `terminal-bench-core` rows.
2. Use `task_id_subset` for `0.1.0` and `0.1.1` instead of just listing downloaded directories; variants may be represented as registry task IDs.
3. Download `0.1.1` with current `terminal-bench`.
4. Download `0.1.0` with `terminal-bench==0.2.3` because current CLI rejects it as incompatible.
5. Download `terminal-bench@2.0` with Harbor.
6. Parse:
   - old format: `task.yaml`, `Dockerfile`, `run-tests.sh`, `solution.sh`, `tests/`
   - Harbor format: `task.toml`, `instruction.md`, `environment/`, `tests/`, `solution/`
7. Emit CSV/JSON/Markdown with version, task ID, category, difficulty, tags, local path, Docker image/resources if present, and instruction excerpt.

Pitfall: in `0.1.0`, the registry includes `incompatible-python-fasttext_with_hint`; locally this maps to the `incompatible-python-fasttext` directory and the hinted description variant. Do not treat the apparent missing directory as absent without checking variants in `task.yaml`.

## Leaderboard-valid caveats

For official-style comparisons, do not modify task timeouts/resources. Harbor 2.0 submission docs require at least 5 trials per task (`-k 5`) and prohibit agents from accessing the Terminal-Bench website/GitHub repo during runs, because that can become reward hacking. If a user wants to evaluate Hermes or another custom agent, implement the benchmark's custom agent interface/wrapper rather than hand-driving tasks outside the harness.