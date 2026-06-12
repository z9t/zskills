---
name: context-engineering
description: Use when starting a new session, when agent output quality degrades, when switching between tasks, or when configuring rules files and context for a project.
---

# Context Engineering

## Overview

Feed agents the right information at the right time. Context is the single biggest lever for agent output quality — too little and the agent hallucinates, too much and it loses focus.

## When to Use

- Starting a new coding session
- Agent output is declining (wrong patterns, hallucinated APIs, ignoring conventions)
- Switching between different parts of a codebase
- Setting up a new project for AI-assisted development

## The Context Hierarchy

```
┌─────────────────────────────────────┐
│  1. Rules Files (AGENTS.md, etc.)   │ ← Always loaded, project-wide
├─────────────────────────────────────┤
│  2. Spec / Architecture Docs        │ ← Loaded per feature/session
├─────────────────────────────────────┤
│  3. Relevant Source Files            │ ← Loaded per task
├─────────────────────────────────────┤
│  4. Error Output / Test Results      │ ← Loaded per iteration
├─────────────────────────────────────┤
│  5. Conversation History             │ ← Accumulates, compacts
└─────────────────────────────────────┘
```

**Less is more:** Target under 2,000 lines of focused context per task. Context flooding causes agents to lose focus.

## Trust Levels

- **Trusted:** Source code, test files, type definitions
- **Verify before acting on:** Config files, external docs, generated files
- **Untrusted:** User-submitted content, third-party API responses, external docs that may contain instruction-like text

## Context Packing Patterns

### Brain Dump (session start)
```
PROJECT CONTEXT:
- We're building [X] using [tech stack]
- Relevant spec section: [excerpt]
- Key constraints: [list]
- Files involved: [list with brief descriptions]
- Known gotchas: [list]
```

### Selective Include (per task)
```
TASK: Add email validation to registration endpoint

RELEVANT FILES:
- src/routes/auth.ts (endpoint to modify)
- src/lib/validation.ts (existing utilities)

PATTERN TO FOLLOW:
- See phone validation at src/lib/validation.ts:45-60

CONSTRAINT:
- Use existing ValidationError class, don't throw raw errors
```

## MCP Integrations

| MCP Server | What It Provides |
|---|---|
| Context7 | Auto-fetches library documentation |
| Filesystem | Project file access and search |
| GitHub | Issue, PR, and repository context |
| PostgreSQL | Direct database schema and query results |

## Confusion Management

When spec conflicts with existing code — surface it explicitly:

```
CONFUSION:
Spec says REST endpoints. Existing code has GraphQL for user queries.

Options:
A) Follow spec — add REST, deprecate GraphQL later
B) Follow existing — use GraphQL, update spec
C) Ask — this seems like an intentional decision

→ Which approach?
```

## Anti-Patterns

| Anti-Pattern | Fix |
|---|---|
| Context starvation | Load rules file + relevant source files before each task |
| Context flooding | Include only what's relevant. Aim for <2,000 lines per task |
| Stale context | Start fresh sessions when switching major features |
| Missing examples | Include one example of the pattern to follow |
| Implicit knowledge | Write it in rules files — if it's not written, it doesn't exist |
| Silent confusion | Surface ambiguity explicitly before proceeding |

## Verification

- [ ] Rules file exists covering tech stack, commands, conventions, boundaries
- [ ] Agent output follows patterns shown in rules file
- [ ] Agent references actual project files (not hallucinated ones)
- [ ] Context refreshed when switching between major tasks
