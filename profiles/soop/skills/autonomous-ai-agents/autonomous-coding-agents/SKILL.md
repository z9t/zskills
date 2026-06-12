---
name: autonomous-coding-agents
description: "Class-level delegation to coding CLIs and workers: Claude Code, Codex, OpenCode, and Kanban lanes."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [agents, coding, delegation, claude-code, codex, opencode, kanban]
---

# Autonomous Coding Agents

Use this umbrella when delegating implementation, code review, refactors, or long-running coding work to autonomous coding CLIs or worker lanes.

## Tool choice

- **Claude Code**: strong for large codebase edits, multi-file refactors, and PR-sized implementation.
- **Codex**: strong for CLI-driven coding tasks and patch generation; use ACP only when explicitly configured.
- **OpenCode**: useful for feature implementation and PR review where that CLI is available.
- **Kanban lanes/workers**: use when work should be decomposed, queued, and tracked across worker roles.

## Delegation contract

Always pass a self-contained prompt: repo path, branch constraints, desired behavior, files/tests to run, style constraints, and explicit forbidden actions. Subagents/CLIs do not know this chat unless you include the context.

## Verification

Do not trust a worker self-report for side effects. Verify file diffs, test output, branch state, PR URLs, or other handles yourself before reporting success.

## Safety and scope

- Keep workers inside the intended repo/workdir.
- Avoid unbounded background runs unless tracked and notified.
- Require exact changed-file summaries and validation commands from workers.
- For PR work, inspect final diff and run at least targeted tests before handoff.

## Kanban pattern

For larger work: orchestrator decomposes, worker implements, reviewer checks, and final owner verifies. Keep tasks small enough to review independently and include acceptance criteria on every card.
