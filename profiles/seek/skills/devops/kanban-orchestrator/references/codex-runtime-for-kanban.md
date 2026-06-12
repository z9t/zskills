# Codex App-Server Runtime for Kanban Workers

When `model.openai_runtime: codex_app_server` is enabled, Kanban dispatcher
spawns workers that run on Codex's own execution engine rather than Hermes'
default tool loop. Workers get Codex's sandboxed shell, `apply_patch`, native
plugins (Linear, GitHub, Gmail), AND Kanban handoff tools via MCP callback.

## Enabling

```yaml
# In the worker profile config (zscout, zsoop, etc.)
model:
  default: openai-codex/gpt-5.5
  provider: openai-codex
  openai_runtime: codex_app_server
```

When the dispatcher spawns a worker, it inherits the runtime config.

## What Works Inside Codex Workers

**Codex native tools (always available):**
- `shell` — sandboxed terminal commands
- `apply_patch` — structured multi-file diffs
- `update_plan` — internal todo tracker
- `view_image` — image loading
- `web_search` — built-in search

**Kanban tools via MCP callback:**
- `kanban_show` / `kanban_list` — read board state
- `kanban_complete` / `kanban_block` — worker handoff
- `kanban_heartbeat` — liveness signal
- `kanban_comment` — thread updates
- `kanban_create` / `kanban_unblock` / `kanban_link` — orchestrator ops

**Hermes tools via MCP callback:**
- `web_search` / `web_extract` (Firecrawl)
- Full browser automation
- `vision_analyze`, `image_generate`
- `skill_view`, `skills_list`
- `text_to_speech`

## What's NOT Available

- `delegate_task` — needs mid-loop AIAgent state
- `memory` — Hermes persistent memory
- `session_search` — cross-session search
- `todo` — use Codex's `update_plan` instead

## Sandboxing

When `HERMES_KANBAN_TASK` is set, Hermes auto-adds the board DB directory and
Kanban workspace paths as extra writable roots. `kanban_complete` / `kanban_block`
can write to the board without `:danger-no-sandbox`.

## Prerequisites

- Codex CLI installed: `curl -fsSL https://raw.githubusercontent.com/openai/codex/main/scripts/install.sh | bash`
- `codex login` authenticated with ChatGPT subscription
- `codex app-server --health` verifies it starts
- Worker profile has `openai_runtime: codex_app_server`

## Reference

Full docs: `website/docs/user-guide/features/codex-app-server-runtime.md`
Local copy: `/Users/max/know/max_knowall/Hermes reference/hermes-agent/website/docs/user-guide/features/codex-app-server-runtime.md`
