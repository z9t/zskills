---
name: autonomous-coding-agents
description: "Use when delegating coding, refactoring, PR review, or implementation work to external autonomous coding CLIs such as Claude Code, Codex, or OpenCode while Hermes remains orchestrator and verifier."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [autonomous-agents, coding-agents, claude-code, codex, opencode, delegation, worktrees]
    related_skills: [subagent-driven-development, github-pr-workflow, requesting-code-review]
---

# Autonomous Coding Agents

## Overview

Use this umbrella skill when Hermes should orchestrate an external coding agent CLI. The external agent can implement, refactor, test, or review, but Hermes remains responsible for scoping, isolation, monitoring, diff review, verification, and final user-facing claims.

Supported lanes:

- **Claude Code** — Anthropic's coding agent CLI (`claude`). Strong for large codebase work and long autonomous sessions.
- **Codex CLI** — OpenAI's coding agent CLI (`codex`). Good for implementation/refactor/review lanes inside git workspaces.
- **OpenCode** — provider-agnostic open-source coding agent (`opencode`). Useful when the user wants local/provider-flexible autonomous coding.

## When to Use

Use when:

- The user explicitly asks for Claude Code, Codex, OpenCode, or an external coding agent.
- A coding task is large enough to benefit from an isolated implementation lane.
- Parallel workstreams can be safely split across worktrees or scratch directories.
- You need a second agent for review, refactor proposals, or implementation options.

Do **not** use when a direct edit/test loop is faster, the task needs secrets, or the repo state is too ambiguous to delegate safely.

## Universal Orchestration Workflow

1. **Ground the repo state.** Check `pwd`, `git status --short`, active branch, and relevant tests before launching a lane.
2. **Choose isolation.** Prefer a git worktree or scratch copy for risky/parallel work. Do not let an external agent mutate unrelated user changes.
3. **Write a bounded prompt.** Include objective, files, constraints, test commands, and what counts as done. Forbid publishing/merging unless explicitly requested.
4. **Launch with tracking.** Use `terminal(..., background=true, notify_on_complete=true)` for long bounded runs, or PTY only for truly interactive CLIs.
5. **Reconcile the diff.** Inspect changed files and reject unrelated churn. External agent output is not a proof of correctness.
6. **Verify independently.** Run tests/lints/builds yourself from the resulting workspace.
7. **Report grounded results.** Include actual commands run and their outcomes.

## Claude Code Lane

Prerequisites: `npm install -g @anthropic-ai/claude-code`, then authenticate with `claude auth login` or the user's configured method. Check health with:

```bash
claude auth status --text
claude doctor
```

Typical non-interactive pattern:

```bash
claude -p "<bounded implementation prompt>" --dangerously-skip-permissions
```

Use only in an isolated workspace if granting broad file permissions. Prefer a precise prompt and verify all changes afterward.

## Codex Lane

Prerequisites: Codex CLI installed and authenticated. Use for features, refactors, PR review, and batch issue fixing in a git repo.

Typical pattern:

```bash
codex exec "<bounded implementation prompt>"
```

For Kanban contexts, Hermes remains task owner: Codex is an implementation lane, not a Kanban worker. Hermes must reconcile, test, and write the final card handoff.

## OpenCode Lane

Prerequisites: `opencode` installed and provider credentials configured. Use when the user asks for OpenCode or wants a provider-agnostic local coding agent.

Typical pattern:

```bash
opencode run "<bounded implementation prompt>"
```

OpenCode may run long sessions; track with Hermes background processes and poll logs for progress only when useful.

## Prompt Template

```text
You are an implementation lane inside <repo>. Goal: <specific outcome>.
Constraints:
- Do not publish, push, merge, or alter unrelated files.
- Preserve existing user changes.
- Run: <test commands>.
- Return a concise summary of files changed, tests run, failures, and any unresolved questions.
Relevant files/context:
- <paths and issue details>
```

## Common Pitfalls

1. **Trusting the agent's self-report.** Always inspect diff and run verification yourself.
2. **No isolation.** External agents can modify broad areas; use worktrees/scratch dirs for risky tasks.
3. **Unbounded prompts.** Vague prompts cause churn. Give explicit done criteria and test commands.
4. **Silent background runs.** Long bounded runs need `notify_on_complete=true` so completion is surfaced.
5. **Credential prompts.** Do not type secrets; stop and ask the user to authenticate directly.

## Verification Checklist

- [ ] Repo state captured before delegation.
- [ ] External lane ran in a safe workspace.
- [ ] Diff reviewed for scope and quality.
- [ ] Tests/lints/builds run by Hermes after reconciliation.
- [ ] Final response distinguishes verified facts from agent self-report.
