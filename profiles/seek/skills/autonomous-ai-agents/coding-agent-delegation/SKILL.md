---
name: coding-agent-delegation
description: Delegate coding tasks to external AI coding agents (Claude Code, Codex CLI, OpenCode) via Hermes terminal. Covers orchestration patterns, auth setup, one-shot and interactive modes, and agent-specific pitfalls.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [coding-agent, delegation, claude, codex, opencode, orchestration]
    related_skills: [hermes-agent, kanban-worker, requesting-code-review]
---

# Coding Agent Delegation

Delegate coding tasks to any of three external AI coding agent CLIs. Each agent has distinct auth, CLI flags, and orchestration patterns — this skill covers all three in labeled subsections.

## When to Use

- Implementing features, refactoring, or fixing bugs in a git repo
- Running batch code reviews across a project
- Any bounded implementation task where a dedicated coding agent would be faster
- When you're already orchestrating a multi-step plan and want to parallelize implementation

**Do NOT use for:** one-liner fixes you can do directly, or tasks where the external agent's auth/startup overhead exceeds the time saved.

---

## Before Starting: Common Prerequisites

- Git repo (all three agents require a git repo or refuse to run)
- Working directory set to the project root
- Sufficient API quota on the target provider

---

## Claude Code

Orchestrate [Claude Code](https://code.claude.com/docs/en/cli-reference) via Hermes terminal.

### Prerequisites

```bash
npm install -g @anthropic-ai/claude-code
# First-time auth
claude auth login             # browser OAuth
claude auth login --console   # API key billing
claude doctor                 # health check
```

### Mode 1: Print Mode (PREFERRED — one-shot, no PTY needed)

```bash
claude -p 'Add error handling to all API calls in src/' --allowedTools 'Read,Edit' --max-turns 10
```

Print mode skips ALL interactive dialogs (no workspace trust, no permission confirmations). Best for CI/CD and automation.

**Key flags:**
- `-p "prompt"` — one-shot execution, exits when done
- `--allowedTools` — restrict tools (Read, Edit, Bash, etc.)
- `--max-turns N` — bound the turns
- `--json-schema 'schema'` — structured data extraction
- `--output-format json` — JSON output

### Mode 2: Interactive PTY via tmux (multi-turn)

```bash
terminal(command="tmux new-session -d -s claude-work -x 140 -y 40")
terminal(command="tmux send-keys -t claude-work 'cd /path/to/project && claude' Enter")
# Send tasks
terminal(command="sleep 5 && tmux send-keys -t claude-work 'Refactor auth module to use JWT' Enter")
# Monitor
terminal(command="tmux capture-pane -t claude-work -p -S -50")
# Exit
terminal(command="tmux send-keys -t claude-work '/exit' Enter")
```

### Pitfalls

- **Print mode is recommended** — interactive PTY is fragile with tmux buffer sizing and timing
- **Reduced quality when piping:** `cat file | claude -p "analyze"` loses some context vs direct file access
- **Version check:** requires v2.x+. `claude --version` to verify.
- **SSO auth:** `claude auth login --sso` for Enterprise

---

## Codex CLI

Orchestrate [Codex](https://github.com/openai/codex) (OpenAI's autonomous coding agent CLI).

### Prerequisites

```bash
npm install -g @openai/codex
```

Auth: Either `OPENAI_API_KEY` env var or Codex OAuth credentials from `claude --login` flow. For Hermes, `model.provider: openai-codex` uses Hermes-managed Codex OAuth from `~/.hermes/auth.json`.

### One-Shot

```bash
terminal(command="codex exec 'Add dark mode toggle to settings'", workdir="~/project", pty=true)
```

For scratch work (Codex needs a git repo):
```bash
terminal(command="cd $(mktemp -d) && git init && codex exec 'Build a snake game in Python'", pty=true)
```

### Background (long tasks)

```bash
terminal(command="codex exec --full-auto 'Refactor the auth module'", workdir="~/project", background=true, pty=true)
# Monitor
process(action="poll", session_id="<id>")
process(action="submit", session_id="<id>", data="yes")  # answer question
```

### Key Flags

| Flag | Effect |
|------|--------|
| `exec "prompt"` | One-shot execution, exits when done |
| `--full-auto` | Sandboxed but auto-approves file changes in workspace |
| `--yolo` | No sandbox, no approvals (fastest, most dangerous) |

### Pitfalls

- **Must run inside a git repository** — Codex refuses to run outside one
- **Auth may be in ~/.codex/auth.json** (not OPENAI_API_KEY) — don't assume missing env var means missing auth
- **PTY required** (`pty=true`) — Codex is an interactive terminal app
- **For PR reviews:** clone to a temp directory for safe review

---

## OpenCode CLI

Orchestrate [OpenCode](https://opencode.ai) as an autonomous coding worker.

### Prerequisites

```bash
npm i -g opencode-ai@latest   # or brew install anomalyco/tap/opencode
opencode auth login            # or set OPENROUTER_API_KEY etc.
```

### One-Shot

```bash
terminal(command="opencode run 'Add retry logic to API calls and update tests'", workdir="~/project")
```

Attach context files: `opencode run 'Review this config' -f config.yaml`
Show thinking: `opencode run 'Debug CI failures' --thinking`
Force model: `opencode run 'Refactor' --model openrouter/anthropic/claude-sonnet-4`

### Interactive (Background TUI)

```bash
terminal(command="opencode", workdir="~/project", background=true, pty=true)
```

### Key Flags

| Flag | Effect |
|------|--------|
| `run "prompt"` | One-shot non-interactive execution |
| `-f <file>` | Attach context files |
| `--thinking` | Show model reasoning |
| `--model <name>` | Override the default model |

### Pitfalls

- **Binary resolution:** `which -a opencode` to check which binary resolves
- **Environment mismatch:** Shell environments resolve different binaries. Pin explicit path: `$HOME/.opencode/bin/opencode`
- **PTY required** for interactive sessions
