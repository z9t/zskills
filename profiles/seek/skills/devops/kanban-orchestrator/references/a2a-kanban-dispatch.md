# A2A-to-Kanban Dispatch Bridge

Pattern for building a real agent-to-agent dispatch server that routes through
Kanban instead of calling an LLM directly.

## Architecture

```
A2A client → POST / (JSON-RPC message/send)
  → KanbanDispatcher.execute()
    → parse @agent_name from message
    → hermes kanban create --assignee <target>
    → poll kanban.db (WAL, read-only, 3s interval)
    → return result as A2A Artifact
```

## Key decisions

### Why Kanban instead of direct invocation
Each Hermes profile already has a Kanban dispatcher running in its gateway.
A2A tasks land as Kanban cards → dispatcher picks them up → profile processes
→ marks done → A2A server detects completion → returns result. No new
infrastructure per profile.

### Cross-machine dispatch
Profiles live on different machines. The A2A server detects whether the target
is local (Z-side, on z9t-hub) or remote (Max's Mac) and routes accordingly:

- **Z-side profiles**: `hermes kanban create` directly on z9t-hub
- **Local profiles**: `ssh max@maxs-macbook-pro hermes kanban create` via Tailscale

SSH key must be authorized. The z9t-hub→Mac key exchange:
```bash
# On z9t-hub
cat ~/.ssh/id_ed25519.pub
# On Mac
echo "ssh-ed25519 AAA... z9t-hub@z9t-hub" >> ~/.ssh/authorized_keys
```

### Target agent parsing
Two conventions supported:
- `@agent_name message` — prefix with @
- `target: agent_name\nmessage` — first-line directive

### SQLite safety (critical)
The polling loop reads kanban.db repeatedly. Without precautions, concurrent
access from the A2A server + Kanban dispatcher + Kanban workers corrupts the DB.

**Required:**
1. Open with `mode=ro` (read-only) for polling: `sqlite3.connect("file:...?mode=ro", uri=True)`
2. Set WAL mode: `PRAGMA journal_mode=WAL`
3. Set busy timeout: `PRAGMA busy_timeout=2000`
4. Close connection after each poll — never hold connections open
5. Keep poll interval ≥3s — don't hammer the DB

**Recovery if corruption occurs:**
```bash
# Kill any process holding the DB open
fuser /path/to/kanban.db
kill <pid>

# Save corrupted copy
cp kanban.db kanban.db.corrupt-$(date +%Y%m%d-%H%M)

# Reinitialize
hermes kanban init
```

### Agent card directory
All profiles get agent cards as JSON files. Served at `/.well-known/agent-cards/`:
```json
{
  "name": "profile_name",
  "description": "...",
  "version": "1.0",
  "skills": [...]
}
```

Multi-card endpoint returns all agents. Single-card at `/.well-known/agent-cards/{name}`.

## Full server template

See `/home/z9t-hub/.config/z9t/hermes/a2a_server.py` for the working implementation.
Key classes:

- `KanbanDispatcher(AgentExecutor)` — replaces direct LLM call with Kanban dispatch
- `_parse_target(message)` — extracts @agent_name
- `_create_kanban_task(target, message, id)` — creates task via hermes CLI or SSH
- `_poll_kanban(kanban_id, deadline)` — polls kanban.db with WAL safety
- `agent_cards_index/agent_card_by_name` — serves card directory

## Pitfalls

- **Wrong SSH username** — z9t-hub's default user is `z9t-hub`, Mac's is `max`.
  Always use `max@hostname` for Mac connections.
- **Message quoting through SSH** — use `shlex.quote()` for all arguments when
  building SSH command strings. The `subprocess.run(["ssh", host, command_string])`
  pattern passes through a remote shell.
- **Board selection** — `hermes kanban create` uses the default board. If multiple
  boards exist, tasks may land on the wrong one. Check with `kanban boards list`.
- **Event queue closure** — if the A2A server restarts while a task is polling,
  the event queue closes and the client gets no response. Tasks still complete on
  the Kanban board; the client must poll separately.
