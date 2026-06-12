---
name: autonomous-coding-agents
description: "Use when delegating coding work to external autonomous coding CLIs such as Claude Code, Codex, or OpenCode. Covers one-shot, background, PR review, worktree, and PTY orchestration patterns."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [autonomous-agents, coding, claude-code, codex, opencode, delegation]
    related_skills: [delegate]
---

# Autonomous Coding Agents

## Overview

Use external coding CLIs when a task benefits from an isolated coding worker that can inspect a repository, edit files, run tests, and report back. This umbrella covers Claude Code, Codex, and OpenCode orchestration from Hermes.

## When to Use

- User explicitly asks for Claude Code, Codex, OpenCode, or an external coding worker.
- Large feature/refactor/debugging task where isolated context is helpful.
- Parallel issue fixing in separate worktrees.
- PR review or cleanup where an independent reviewer improves quality.

Do **not** use for simple file edits, single-command checks, or tasks requiring mid-run user decisions.

## Universal Preconditions

```bash
git status --short --branch
pwd
```

Use a clean worktree or create an isolated worktree. External agents can be aggressive; never point them at unrelated dirty changes.

## Choosing a Worker

| Worker | Best for | Notes |
|---|---|---|
| Claude Code | Complex multi-file features, refactors, repo reasoning | `claude -p` for non-interactive; PTY/tmux for multi-turn |
| Codex | OpenAI-backed feature work, PR review, batch fixes | Requires git repo; use PTY when the CLI needs it |
| OpenCode | Provider-agnostic open-source coding sessions | Good for long-running TUI/background sessions |

## One-Shot Pattern

```bash
# Claude Code
claude -p "Implement ... Run tests and summarize exact commands/output."

# Codex
codex "Implement ... Run tests and summarize exact commands/output."

# OpenCode
opencode run "Implement ... Run tests and summarize exact commands/output."
```

For bounded long tasks, run via `terminal(background=true, notify_on_complete=true)` and later inspect logs with `process`.

## Interactive / PTY Pattern

Use PTY only for tools that require a terminal UI or auth dialogs:

```python
terminal(command="codex", pty=True, background=True)
```

Handle trust/permission dialogs explicitly. Do not approve dangerous permission bypasses unless the user has clearly authorized the scope.

## Parallel Worktrees

```bash
git worktree add ../repo-task-a -b task/a
 git worktree add ../repo-task-b -b task/b
```

Give each worker one worktree and one narrowly scoped objective. Merge manually after review.

## PR Review Pattern

Ask the worker for evidence-backed findings only:

- critical correctness/security issues
- missing tests
- maintainability regressions
- performance problems with concrete evidence

Then verify any claimed finding yourself before reporting it as fact.

## Common Pitfalls

1. **Launching in the wrong directory.** Always print `pwd` and `git status` first.
2. **Letting a worker touch dirty user changes.** Use a clean branch/worktree.
3. **Silent background jobs.** Use `notify_on_complete=true` for bounded agent runs.
4. **Trusting worker self-reports.** Verify files, tests, PRs, and command output yourself.
5. **Nested delegation loops.** Give workers self-contained prompts; do not ask them to ask the user.

## Verification Checklist

- [ ] Worker choice matched the task and installed/auth status.
- [ ] Worktree/branch isolation was verified.
- [ ] Prompt included exact success criteria and test expectations.
- [ ] Results were verified with real commands or file reads.
- [ ] User-facing summary distinguishes verified facts from worker claims.
