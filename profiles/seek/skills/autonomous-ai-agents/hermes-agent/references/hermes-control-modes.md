# Hermes Control Modes — Quick Reference

Seven distinct ways to interact with Hermes Agent.

| # | Mode | Command | Use When |
|---|------|---------|----------|
| 1 | CLI | `hermes chat` | Direct terminal interaction |
| 2 | Gateway | `hermes gateway start` | Persistent, multi-platform (Telegram, Discord, etc.) |
| 3 | API Server | `API_SERVER_ENABLED=true` | Frontend integration (Open WebUI, LobeChat) |
| 4 | ACP | `hermes acp` | Editor integration (VS Code, Zed, JetBrains) |
| 5 | Cron | `hermes cron create "..."` | Scheduled autonomous tasks |
| 6 | Webhooks | `hermes webhook subscribe <name>` | Event-driven from external services |
| 7 | Codex Runtime | `model.openai_runtime: codex_app_server` | ChatGPT subscription, Codex sandbox |

## Mode Details

### 1. CLI
- Full TUI: Rich panels, prompt_toolkit input, skins, spinners
- Slash commands: `/compress`, `/background`, `/model`, `/skills`
- One-shot: `hermes chat -q "query"`

### 2. Gateway
- Runs as background service, listens on messaging platforms
- Same full toolset as CLI
- Kanban dispatcher runs inside gateway by default
- Start: `hermes gateway start` or `hermes gateway install` (systemd)

### 3. API Server
- OpenAI-compatible endpoint at `http://127.0.0.1:8642/v1`
- Any OpenAI-compatible client can connect
- Configure in `.env`: `API_SERVER_ENABLED=true`

### 4. ACP (Agent Control Protocol)
- Runs over stdio for editor integration
- Curated toolset for coding workflows
- Install: `pip install -e '.[acp]'`

### 5. Cron
- Scheduled autonomous agent runs
- Scripts can run WITHOUT agent (`no_agent: true`) for lightweight data collection
- Deliver results to any platform

### 6. Webhooks
- Create routes: `hermes webhook subscribe <name>`
- POST to `/webhooks/<name>` triggers agent run
- Agent receives webhook payload as context

### 7. Codex App-Server Runtime
- Hermes is the shell, Codex is the execution engine
- Uses ChatGPT subscription instead of API keys
- Codex's native tools (shell, apply_patch, sandbox) + Hermes tools via MCP callback
- Kanban fully integrated — workers on Codex runtime get Kanban tools
- Toggle: `/codex-runtime on` / `/codex-runtime off`

## Choosing a Mode

- **One person, one terminal:** CLI
- **Multiple people, multiple platforms:** Gateway
- **Frontend/app integration:** API Server
- **Editor-native coding:** ACP
- **Automated recurring tasks:** Cron
- **External service triggers:** Webhooks
- **ChatGPT subscription, Codex plugins:** Codex Runtime
