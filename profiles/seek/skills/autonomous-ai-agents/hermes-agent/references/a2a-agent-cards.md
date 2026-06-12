# A2A Agent Cards & Kanban Dispatch

Setting up agent-to-agent communication via A2A agent cards + Kanban dispatch.

## Architecture

```
Client (A2A JSON-RPC)                     Hermes profiles
       │                                        │
       ▼                                        │
A2A Server (:8801)                              │
  ├─ KanbanDispatcher.execute()                  │
  │   ├─ Parse @agent_name from message          │
  │   ├─ Create Kanban task → assignee           │
  │   └─ Poll kanban.db until done               │
  │                                              │
  ├─ /.well-known/agent-card.json  (default)     │
  ├─ /.well-known/agent-cards/     (directory)   │
  └─ /.well-known/agent-cards/{name}             │
       │                                         │
       └──────── Kanban dispatch ───────────────►│
              (hermes kanban create --assignee)   │
              (poll kanban.db for completion)     │
```

## Agent card JSON format

```json
{
  "name": "profile_name",
  "description": "What this agent does",
  "version": "1.0",
  "url": "http://localhost:8800/",
  "capabilities": {"streaming": false, "pushNotifications": false},
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [
    {"id": "skill-id", "name": "Skill Name",
     "description": "What this skill does",
     "tags": ["tag1", "tag2"]}
  ]
}
```

Cards live in a flat directory. The server scans `*.json` files and serves them all.

## Creating cards for all profiles

```python
for profile in all_profiles:
    desc = read profile.yaml or SOUL.md
    card = {name, description, skills}
    write to agent_cards/{profile}.json
```

Key lesson: **all profiles get cards**, not just server-side ones. Max corrected this — don't assume only Z-side profiles need A2A discovery. Local profiles need cards too so external agents can discover them.

## A2A server: Kanban dispatch executor

The executor replaces the default MiniMax/Anthropic API call with Kanban task creation:

```python
class KanbanDispatcher(AgentExecutor):
    async def execute(self, context, event_queue):
        prompt = context.get_user_input()
        target = self._parse_target(prompt)    # @agent_name
        clean_msg = self._clean_message(prompt)

        # Create Kanban task
        kanban = hermes kanban create --assignee {target} --body {clean_msg}

        # Poll until done
        while task.status != "done":
            result = sqlite3 poll kanban.db
            await asyncio.sleep(3)

        # Return result
        return Artifact(text=result)
```

### Target parsing
- `@agent_name` prefix in message → route to that profile
- `target: agent_name` first line → route to that profile  
- No target → default "hermes"

### Cross-machine routing
- **Z-side profiles**: create tasks on local kanban.db
- **Local profiles**: need SSH bridge to create tasks on Mac's kanban.db
  - Tailscale hostname: `maxs-macbook-pro` (100.104.64.99)
  - SSH key must be authorized on target

## DB corruption prevention

The Kanban dispatcher polls kanban.db while the Kanban gateway also writes to it. This can corrupt SQLite:

1. **Use read-only connections** for polling: `sqlite3.connect("file:db?mode=ro", uri=True)`
2. **Set WAL mode**: `PRAGMA journal_mode=WAL`
3. **Set busy timeout**: `PRAGMA busy_timeout=2000`
4. **Close connections immediately** after each poll, don't hold open

If corruption occurs:
```bash
# Backup first
cp kanban.db kanban.db.corrupt-$(date +%Y%m%d-%H%M)

# Reinitialize (loses tasks, safer than broken DB)
hermes kanban init

# Recreate essential tasks
```

## Deployment

```bash
# Deploy server code
scp a2a_server.py z9t-hub:/path/to/server/

# Deploy cards
scp agent_cards/*.json z9t-hub:/path/to/agent_cards/

# Restart (user systemd service)
kill $PID  # auto-restart picks up new code
```

## Testing

```bash
# Check card directory
curl http://z9t-hub:8801/.well-known/agent-cards/

# Send to Z-side profile (works)
curl -X POST http://z9t-hub:8801/ -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"message/send","params":{"message":{
    "messageId":"test-1","role":"user",
    "parts":[{"text":"@zscout reply ZSCOUT-ACK"}]}},"id":1}'

# Send to local profile (needs SSH bridge)
curl ... -d '{"...":"@seek reply ACK"}'
```
