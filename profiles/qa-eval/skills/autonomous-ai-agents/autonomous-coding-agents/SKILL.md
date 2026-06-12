---
name: autonomous-coding-agents
description: "Umbrella for delegating coding work to autonomous agents: Claude Code, Codex, OpenCode, Kanban lanes, and subagent-driven development."
version: 1.0.0
metadata:
  hermes:
    tags: [agents, coding, delegation, codex, claude-code, opencode, kanban]
---

# Autonomous Coding Agents

Use this umbrella when the task is large enough to benefit from a dedicated coding agent, parallel workstreams, or an agent lane in a Kanban workflow. The goal is to delegate execution while retaining orchestration, verification, and final responsibility.

## Choose the lane/tool

- `delegate_task` — in-process Hermes subagent for bounded research, code review, or coding subtasks; best default when no external CLI is required.
- Claude Code CLI — repository coding agent for feature work/PRs when configured.
- Codex CLI — repository coding agent for feature work/PRs when configured; use as a lane inside Kanban when the card calls for it.
- OpenCode CLI — alternate coding agent when installed/configured.
- Kanban orchestrator/worker lane — for decomposed multi-card execution where a worker must obey card scope and report evidence.

Do not invent an ACP/CLI configuration. Only invoke a specific external agent when the user or environment confirms it is installed and configured.

## Delegation discipline

1. Pass complete context: repo path, branch, task, constraints, relevant errors, expected output format, and language/tone if non-English.
2. Bound the task: what files may be touched, what tests to run, and what counts as done.
3. Require verifiable output: changed file paths, commands run, test results, PR/commit IDs only if actually created.
4. Verify the subagent's claimed results yourself with file reads, git diff, tests, or API calls before reporting success.
5. Keep only one authoritative final summary; child-agent self-reports are not proof.

## Repository workflow

Before launching a coding agent:

```bash
git status --short
git branch --show-current
git remote -v
```

After it finishes:

```bash
git diff --stat
git diff
# run relevant project tests/builds
```

If the agent created side effects (commit, PR, deployment), verify by reading git/GitHub/deployment state.

## Kanban lane notes

Kanban workers must stay inside the card scope, avoid opportunistic refactors, and provide evidence for every completed acceptance criterion. Orchestrators should decompose work into bite-sized cards and avoid doing worker implementation inline.

## Failure handling

- If an agent stalls or produces low-quality changes, inspect logs/diff, salvage useful work, and either patch manually or relaunch with narrower instructions.
- If tests fail, diagnose before asking for another pass.
- Never run recursive background delegations that outlive the current turn unless the user requested a scheduled/background job.
