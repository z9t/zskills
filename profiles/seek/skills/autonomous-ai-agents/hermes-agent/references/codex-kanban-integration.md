# Codex App-Server Runtime + Kanban

When `model.openai_runtime: codex_app_server` is enabled, Hermes hands
agent turns to the Codex CLI for execution. Codex provides its own toolset
(shell, apply_patch, sandbox) and Hermes provides additional tools via an
MCP callback.

## Enabling

```yaml
# config.yaml
model:
  default: openai-codex/gpt-5.5
  provider: openai-codex
  openai_runtime: codex_app_server
```

Or toggle in-session: `/codex-runtime on` / `/codex-runtime off`

## Tool Availability

### Codex Native (always available)
- `shell` — arbitrary sandboxed commands
- `apply_patch` — structured multi-file diffs
- `update_plan` — internal todo tracker
- `view_image` — load images into conversation
- `web_search` — Codex's built-in search

### Hermes via MCP Callback
- `web_search` / `web_extract` (Firecrawl)
- `browser_navigate`, `browser_click`, `browser_type`, `browser_snapshot`, etc.
- `vision_analyze`, `image_generate`
- `skill_view`, `skills_list`
- `text_to_speech`
- **Kanban tools:** `kanban_show`, `kanban_list`, `kanban_complete`, `kanban_block`,
  `kanban_comment`, `kanban_heartbeat`, `kanban_create`, `kanban_unblock`, `kanban_link`

### NOT Available
- `delegate_task` — needs mid-loop AIAgent state
- `memory` — Hermes persistent memory store
- `session_search` — cross-session search
- `todo` — use Codex's `update_plan` instead

## Kanban Integration

Kanban workers fully work on the Codex runtime. The dispatcher sets
`HERMES_KANBAN_TASK` in the env, Codex inherits it, and the MCP callback
exposes Kanban tools.

**Worker:** `kanban_show` to read task, do work via Codex shell, `kanban_complete`
to hand off, `kanban_block` to escalate, `kanban_heartbeat` during long ops.

**Orchestrator:** `kanban_create` to fan out, `kanban_link` for dependencies,
`kanban_unblock` to re-queue blocked tasks.

**Sandboxing:** When `HERMES_KANBAN_TASK` is set, Hermes auto-adds the board DB
directory and Kanban workspace paths as extra writable roots. No
`:danger-no-sandbox` needed for `kanban_complete` to write to the DB.

## Cron + Codex

Cron jobs on a profile with `openai_runtime: codex_app_server` run on Codex.
Same tool rules apply. Auxiliary tasks (title generation, compression, vision)
also flow through Codex when configured.

## Pitfalls

- **OAuth required.** `model.provider: openai-codex` uses ChatGPT subscription
  auth, not API keys. Run `hermes model` → pick OpenAI Codex → authenticate.
- **Approval prompts.** Each continuation on `/goal` is a fresh Codex turn,
  meaning more approval prompts on long-running goals. Set
  `default_permissions = ":workspace"` (Hermes does this automatically).
- **Not for delegate-heavy workflows.** If your agent needs `delegate_task`,
  `memory`, or `session_search`, stay on the default runtime.
