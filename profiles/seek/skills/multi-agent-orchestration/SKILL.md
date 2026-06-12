---
name: multi-agent-orchestration
description: Wire up multiple Hermes profiles as a collaborative design/development team. Each profile gets an A2A AgentCard, a Pidge inbox for structured handoffs, and a SOUL.md defining its role. Covers the relay pattern (agent A → Pidge → agent B → Pidge → agent C → back to A) with peer review at each stage.
version: 1.0.0
metadata:
  hermes:
    related_skills:
      - agent-pipeline-spawning  # data processing pipelines — adjacent pattern
      - profile-distribution     # packaging profiles for distribution
      - profile-personality-authoring  # writing SOUL.md
---

# Multi-Agent Orchestration

Set up multiple Hermes profiles to communicate, hand off work, and review each other's output in a self-perpetuating relay loop.

## When to use

- A design/implement/polish team that iterates without human intervention
- Any multi-stage pipeline where each stage is a different Hermes profile with different skills and perspective
- Peer-review workflows where one agent's output is reviewed by the other agents before it moves forward
- Never needing to re-explain context because each handoff carries the full state

## Architecture

```
Profile A (designer)           Profile B (swiftui)           Profile C (animator)
  ┌─────────────────┐           ┌─────────────────┐           ┌─────────────────┐
  │ SOUL.md          │           │ SOUL.md          │           │ SOUL.md          │
  │ AgentCard (A2A)  │           │ AgentCard (A2A)  │           │ AgentCard (A2A)  │
  │ Pidge inbox      │◄──────────│ Pidge inbox      │◄──────────│ Pidge inbox      │
  │ Config.yaml      │           │ Config.yaml      │           │ Config.yaml      │
  │ Gateway running  │           │ Gateway running  │           │ Gateway running  │
  └───────┬──────────┘           └───────┬──────────┘           └───────┬──────────┘
          │ Pidge send                    │ Pidge send                    │ Pidge send
          └──────────────────────────────►└──────────────────────────────►└──────────────────►
           (handoff + review msg)          (handoff + review msg)          (back to Profile A)
```

## Setting up a multi-agent team

### 1. Register profiles

```bash
hermes profile create <name>
```

Each profile gets its own config.yaml with:
- A different model (different strengths per role)
- Appropriate toolsets
- A distinct SOUL.md describing its role

### 2. Write SOUL.md per profile

Each SOUL.md defines:
- **Identity** — who this agent is on the team
- **Pipeline protocol** — which Pidge inbox to read from, which to write to
- **Input format** — what kind of handoff payload to expect
- **Output format** — what to produce and how to package it
- **Round structure** — read → produce → write → read reviews → revise

### 3. Create A2A AgentCards

Each profile needs an agent card at `~/.hermes/agent_cards/<name>.json`:

```json
{
  "name": "<profile-name>",
  "description": "Role description including which model they run",
  "version": "1.0",
  "url": "http://localhost:8800/",
  "capabilities": { "streaming": false, "pushNotifications": false },
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [
    {
      "id": "execute",
      "name": "Execute",
      "description": "Role description"
    }
  ]
}
```

### 4. Set up Pidge inboxes

```bash
# Pidge is at /Users/max/Documents/Code/pidge/pidge or ~/.local/bin/pidge
PIDGE_ROOT=/Users/max/.pidge

# Create agent inbox directories
mkdir -p $PIDGE_ROOT/agents/<name> $PIDGE_ROOT/inbox/<name>

# Verify
$PIDGE_ROOT/../pidge list --for <name> --json
```

### 5. Start gateways

Each profile needs its gateway running for the scheduler to dispatch its work:

```bash
hermes -p <profile> gateway start
```

The creating profile's gateway must also be running — it dispatches the cron jobs.

### 6. Send the seed message

The first handoff uses Pidge send with a JSON payload:

```bash
# Payload must be valid JSON
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from <initiator> \
  --to <first-agent> \
  --kind handoff \
  --summary "Seed: brief description" \
  --payload /path/to/json-payload.json
```

## Pidge handoff protocol

### Message lifecycle

1. **Send** — `pidge send --from <agent> --to <agent> --kind <kind> --summary "..." --payload <json> [--attach <file>]`
2. **Check inbox** — `pidge list --for <agent> --json` (state shows "new")
3. **Receive** — `pidge receive <msg_id>` (claims + decodes in one step)
4. **Process** — do the work
5. **Reply** — `pidge send --from <agent> --to <next-agent> --kind handoff ...`
6. **Complete** — `pidge complete <msg_id>`

### JSON payload requirement

**Critical**: `pidge send --payload` requires a valid JSON file. Plain text will fail with:
```
error: invalid JSON in .../payload.json: Expecting value: line 1 column 1 (char 0)
```

Workaround — wrap text in a JSON envelope:

```python
import json
payload = {"kind": "round1.implementation", "text": implementation_text}
with open("payload.json", "w") as f:
    json.dump(payload, f)
```

Then `pidge send --payload payload.json`.

### Message kinds

| kind | usage |
|------|-------|
| `handoff` | Primary work item — pass to the next agent for processing |
| `review` | Peer feedback — sent back to the producer for revision |
| `seed` | Initial task definition to start the loop |
| `evidence` | Screenshot or artifact capture |

### State machine

```
new → (receive) → claimed → (complete) → complete
                                              ↑
                                        → ack (acknowledged, no further action required)
```

## Round structure (design team example)

Each round follows this pattern per agent:

1. **READ** — `pidge receive` the latest handoff from input inbox
2. **REVIEW** — send a review back to the previous agent: what works, what doesn't
3. **PRODUCE** — do your role's work
4. **SEND** — `pidge send` your output to the next agent's inbox
5. **COMPLETE** — `pidge complete` the original message

After all three agents complete, the cycle restarts with the first agent receiving the polished output as new input.

## Pitfalls

1. **PIDGE_ROOT sandbox issue.** Hermes terminal sandbox resolves `~` to the profile home. Always set `PIDGE_ROOT=/Users/max/.pidge` explicitly when running pidge from inside a cron job or agent session.
2. **Payload must be JSON.** Text files fail silently. Always wrap in a JSON envelope.
3. **Gateways must be running on both ends.** The creating profile's gateway dispatches cron jobs. The target profile's gateway must be running for its agent to execute. Check with `hermes gateway status`.
4. **Cron jobs live in the creator's state.db.** A cron job registered from the seek profile is dispatched by seek's gateway, even if `profile: designer` is set. Each gateway dispatches jobs in its own state.db.
5. **AgentCards aren't auto-created.** Creating a profile via `hermes profile create` does not generate an A2A AgentCard. You must write `~/.hermes/agent_cards/<name>.json` separately.
6. **Pidge receive claims automatically.** You don't need a separate `pidge claim` step — `pidge receive` claims in the same call.

## Alternative: rmux split-pane roundtable

For interactive multi-agent sessions where you want to watch multiple agents
think in parallel (design reviews, eval comparisons), use rmux instead of
Pidge. Supports multiple work types — web (desktop+phone viewport split),
backend (log tail), menubar (screenshot watcher), iOS, and generic. See
`references/rmux-roundtable.md` for the full setup — install
`helvesec/rmux/rmux` and `w3m` via Homebrew, then run the `~/bin/roundtable`
script to get designer/swiftui/animator in a 3-pane split with a live
output pane. Each session gets a DNSdish hostname (`<name>.z`).

## References

- `references/auth-dish-design-pipeline.md` — full example with auth-dish real-world setup
- `references/rmux-roundtable.md` — interactive split-pane multi-agent sessions with rmux
