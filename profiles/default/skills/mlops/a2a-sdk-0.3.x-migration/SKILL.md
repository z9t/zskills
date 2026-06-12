---
name: a2a-sdk-0.3.x-migration
description: Fix and deploy Hermes A2A servers with a2a-sdk 0.3.26 API on WSL2 fleet machines. Handles API changes, AgentCard validation, WSL2 launch limitations, and the current full-Hermes CLI bridge model.
triggers:
  - a2a-sdk 0.3 migration
  - A2AStarlette not found
  - hermes_server.py import error
  - nitro WSL2 a2a deployment
---

# a2a-sdk 0.3.x Migration Guide

## Context
The a2a-sdk Python package at version 0.3.x has significant API changes from earlier versions. This skill captures the correct API usage for 0.3.26 and the current intended Hermes contract:

- A2A Hermes should be a full execution-capable Hermes agent, not a thin model wrapper
- The canonical implementation lives in `z9t-core/z9t/evolve/a2a/hermes_server.py`
- Local config-side launchers should import that canonical server instead of maintaining a second implementation

If the live A2A card advertises only review/prompt behavior, treat that as deployment drift.

## SDK 0.3.26 API

### Imports
```python
from a2a.server.apps import A2AStarletteApplication
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.request_handlers.default_request_handler import DefaultRequestHandler
from a2a.server.request_handlers.rest_handler import RESTHandler
from a2a.server.tasks.inmemory_task_store import InMemoryTaskStore
from a2a.types import (
    AgentCard, AgentCapabilities, AgentSkill,
    TaskState, Artifact, TextPart, Part,
    TaskStatusUpdateEvent, TaskArtifactUpdateEvent,
)
```

### Type name changes (vs older API)
| Old | New |
|-----|-----|
| `TaskArtifact` | `Artifact` |
| `A2AStarlette` | `A2AStarletteApplication` (no longer a callable — use `.build()`) |
| `DefaultRequestHandler(executor)` | `DefaultRequestHandler(agent_executor=executor, task_store=InMemoryTaskStore())` |

### TaskState and TaskStatus (CRITICAL — skill had this wrong)
`TaskState` is a plain Python Enum. `TaskState.working` is the correct member access:
```python
from a2a.types import TaskState, TaskStatus, TaskStatusUpdateEvent
# WRONG:  TaskState.TaskStatus.working   ← this attribute does not exist
# RIGHT:  TaskState.working              ← direct Enum member
event = TaskStatusUpdateEvent(status=TaskStatus(state=TaskState.working))
```

### Correct A2A JSON-RPC method: `message/send`
The correct A2A method name is `"message/send"`, NOT `"tasks/send"`. `SendMessageRequest.method = "message/send"`. If you see "Method not found" on POST /, double-check you're calling the right method name.

### App build pattern
```python
app = A2AStarletteApplication(
    agent_card=card,
    http_handler=DefaultRequestHandler(
        agent_executor=HermesExecutor(),
        task_store=InMemoryTaskStore(),
    ),
).build()
```

### Canonical Hermes bridge model
The preferred `HermesExecutor` does not call MiniMax directly. It bridges into the real Hermes runtime so the A2A endpoint can use tools, shell access, skills, and normal Hermes routing.

Current preferred pattern:
```python
result = await asyncio.to_thread(_run_hermes_cli, context.task_id, prompt)
text = result["response"]
```

The bridge should:
- preserve the A2A `task_id` as the Hermes session identifier
- run Hermes in quiet/programmatic mode
- return final response text as an A2A artifact
- mark the task `completed` after artifact emission

## AgentCard required fields (0.3.x)
All of these are required by pydantic validation:
- `name`, `description`, `url`, `version`
- `capabilities` (AgentCapabilities)
- `default_input_modes` (list[str])
- `default_output_modes` (list[str])
- `skills` (list[AgentSkill]) — each skill requires `id`, `name`, `description`, `tags`

Example agent card JSON:
```json
{
  "name": "Hermes",
  "description": "Full Hermes execution agent — code, shell, debugging, review, planning, and repairs via the local Hermes runtime.",
  "url": "http://localhost:8801/",
  "version": "1.0",
  "capabilities": {"streaming": false, "pushNotifications": false},
  "default_input_modes": ["text"],
  "default_output_modes": ["text"],
  "skills": [
    {"id": "execute", "name": "Execute tasks", "description": "Run full Hermes task execution with tools, files, and shell access", "tags": ["execute", "code", "shell", "tools"]},
    {"id": "review", "name": "Review changes", "description": "Review code, plans, and outputs at a senior level", "tags": ["review", "quality", "architecture"]}
  ]
}
```

## WSL2 systemd limitation
Systemd user mode (`systemctl --user`) does NOT work in WSL2 — it fails with `Failed to connect to bus: No such file or directory`. Use nohup or a wrapper script instead:

```bash
nohup /path/to/venv/bin/python z9t/evolve/a2a/hermes_server.py --port 8801 > /tmp/hermes_server.log 2>&1 &
```

Or a simple run script that sources .env:
```bash
#!/bin/bash
cd /home/user/z9t-core
source /home/user/.hermes/.env
exec /home/user/.hermes/hermes-agent/venv/bin/python z9t/evolve/a2a/hermes_server.py "$@"
```

### Heredoc pitfall when syncing to WSL2
When using `cat <<EOF | ssh ...` to transfer files to WSL2, avoid using `EOF` variants that contain words appearing in the file content (e.g. `HERMES_EOF` if the file contains "hermes"). The shell expands `$hermes` in the heredoc content before sending. Use a neutral delimiter like `ENDOFFILE` or `TRANSFEREND`.

```bash
# WRONG — "hermes" in content causes variable expansion
cat <<HERMES_EOF | sshpass ...
...
HERMES_EOF

# RIGHT — neutral delimiter
cat <<'ENDOFFILE' | sshpass ...
...
ENDOFFILE
```

### RESTHandler vs DefaultRequestHandler (CRITICAL routing fix)
When wiring `A2AStarletteApplication`, do NOT pass `RESTHandler` as `http_handler`. Here's why:

- `A2AStarletteApplication` wires `JSONRPCHandler` internally
- `JSONRPCHandler.on_message_send(request, context)` receives the **already-deserialized** `MessageSendParams` as `request`
- `RESTHandler.on_message_send` calls `await request.body()` — this fails on a Pydantic model (AttributeError: 'MessageSendParams' has no attribute 'body')

The fix: use `DefaultRequestHandler` directly as `http_handler`, NOT `RESTHandler`:
```python
app = A2AStarletteApplication(
    agent_card=card,
    http_handler=DefaultRequestHandler(
        agent_executor=HermesExecutor(),
        task_store=InMemoryTaskStore(),
    ),
).build()
```

## Verification
```bash
# Agent card endpoint (GET)
curl http://localhost:8801/.well-known/agent-card.json

# Server routes should include:
# /                     POST  (JSON-RPC)
# /.well-known/agent-card.json  GET
```

## Troubleshooting

### "Field required: defaultInputModes"
AgentCard is constructed with **explicit keyword args** in build_app(), not the full dict. Ensure you pass `default_input_modes` and `default_output_modes` explicitly:
```python
card = AgentCard(
    ...
    default_input_modes=card_data.get("default_input_modes", ["text"]),
    default_output_modes=card_data.get("default_output_modes", ["text"]),
    ...
)
```

### "DefaultRequestHandler.__init__() missing 1 required positional argument: 'task_store'"
DefaultRequestHandler in 0.3.x requires a task_store. Use `InMemoryTaskStore()` for simple deployments.

### "Method not found" on POST /
Check you are calling `"message/send"`, not `"tasks/send"`. The A2A method name is `message/send`.

### Testing / Pinging an A2A server (curl)
There is NO `/health` endpoint — `curl localhost:8801/health` returns `{"error":{"code":-32601,"message":"Method not found"}}` or `Not Found`. To test connectivity, send a real `message/send` JSON-RPC request:

```bash
# Correct ping — POST with messageId and text parts
curl -s -X POST http://localhost:8801/ \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"message/send","params":{"message":{"messageId":"ping-1","role":"user","parts":[{"type":"text","text":"ping"}]}},"id":1}'

# Expected response: {"id":"<taskId>","jsonrpc":"2.0","result":{"artifacts":[...],"contextId":"...","kind":"task","status":{"state":"working"}}}
```

Key fields in the request:
- `method`: must be `"message/send"` (not `"tasks/send"`)
- `params.message.messageId`: **required** — without it, returns `{"code":-32602,"message":"Invalid parameters","error":{"type":"missing","loc":["params","message","messageId"]...}}`
- `params.message.role`: `"user"`
- `params.message.parts`: `[{"type":"text","text":"<prompt>"}]`

Common HTTP responses from the A2A JSON-RPC server:
| Response | Meaning |
|---|---|
| `{"error":{"code":-32601,"message":"Method not found"}}` | Wrong method name (use `message/send`) |
| `{"error":{"code":-32602,"message":"Invalid parameters","error":{"loc":["params","message","messageId"]...}}}` | Missing `messageId` in params |
| `{"error":{"code":-32603,...,"type":"overloaded_error"}}` | MiniMax API overloaded (retry) |
| `Method Not Allowed` | Tried GET on `/` — only POST works |
| `Not Found` | Endpoint doesn't exist (e.g. `/health`, `/api`, `/status`) |

### `'MessageSendParams' object has no attribute 'body'`
You passed `RESTHandler` as `http_handler`. The `JSONRPCHandler` has already deserialized the request body to `MessageSendParams`, but `RESTHandler` tries to call `request.body()` on it (expecting a Starlette Request). Fix: use `DefaultRequestHandler` as `http_handler` instead.

### `'TaskState' has no attribute 'TaskStatus'`
Use `TaskState.working` directly. `TaskState` is a plain Enum — `TaskStatus` is not a sub-attribute of it.

### A2A card looks reachable but limited
If `/.well-known/agent-card.json` or `/.well-known/agent.json` only advertises review/prompt skills, the server is still a limited wrapper and should not be treated as a full Hermes worker. Fix the deployment, not the planner.

### Deployment anti-drift rule
Do not maintain separate logic in:
- `z9t-core/z9t/evolve/a2a/hermes_server.py`
- `~/.config/z9t/hermes/a2a_server.py`

The config-side launcher should import the canonical `build_app` from `z9t-core`.
