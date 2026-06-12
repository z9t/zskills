# Pidge Handoff Protocol for Agent Relay

This reference documents the exact Pidge commands and lifecycle used in agent-to-agent relay pipelines.

## Sending a Handoff

### JSON payload requirement

`pidge send --payload` requires valid JSON at the path. A `.txt` or `.md` or `.json` file with non-JSON content will error:

```
error: invalid JSON in .../payload.json: Expecting value: line 1 column 1 (char 0)
```

Always wrap text/code artifacts in a JSON envelope:

```python
import json
payload = {
    "kind": "auth-dish.round1.implementation",
    "source": "/path/to/source-wireframe.json",
    "format": "swiftui-code",
    "content": implementation_text,  # multi-line string with code
    "notes": "What was implemented, deviations from wireframe"
}
with open("payload.json", "w") as f:
    json.dump(payload, f, indent=2, ensure_ascii=False)
```

### Inline JSON payloads (small payloads)

For small payloads (under ~1KB), Pidge supports inline embedding. The JSON is stored directly in the manifest rather than written to a separate file on disk:

```bash
# Pidge detects inline-able payloads automatically
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from swiftui \
  --to designer \
  --kind review \
  --summary "Quick review" \
  --payload <(echo '{"kind":"review","feedback":["good layout","needs scrolling"]}')
```

When stored inline, the manifest shows:
```json
"payload_codec": "inline-json",
"payload_inline": true,
"payload_path": null
```

This saves a file write and reduces filesystem churn. Use it for small payloads — reviews, status updates, dictionary proposals. Reserve file-backed payloads for large artifacts (wireframes, code blocks, screenshots). The threshold for auto-inlining is ~1KB.

### Attachments for non-JSON files

Use `--attach` for supporting files that don't need to be inline (screenshots, notes, logs):

```bash
pidge send \
  --from designer \
  --to swiftui \
  --kind handoff \
  --summary "Round N wireframe" \
  --payload /path/to/wireframe-payload.json \
  --attach /path/to/notes.md \
  --no-source-paths
```

`--no-source-paths` strips local filesystem paths from the manifest to avoid leaking environment info.

### Complete command

```bash
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from animator \
  --to designer \
  --kind handoff \
  --summary "Round N polished" \
  --payload /Users/max/Documents/Code/auth-dish-pipeline/polished-payload.json \
  --attach /Users/max/Documents/Code/auth-dish-pipeline/animation-notes-round-1.txt
```

## Receiving and Claiming

### Check inbox

```bash
PIDGE_ROOT=/Users/max/.pidge pidge list --for designer --json
```

Returns JSON array of messages with `state` field: `"new"`, `"claimed"`, `"complete"`.

### Claim and decode

```bash
PIDGE_ROOT=/Users/max/.pidge pidge receive <msg_id>
```

This claims the message (sets state to `claimed`) and prints a human-readable summary. The raw payload is at `~/.pidge/messages/<msg_id>/payload.json`.

### Marking complete

```bash
PIDGE_ROOT=/Users/max/.pidge pidge complete <msg_id>
```

Sets state to `complete`. The consumer should do this after forwarding work to the next agent in the chain.

## Review Messages

Reviews use `--kind review` (not `handoff`). They're sent alongside the work handoff in the same direction:

```bash
# From the consumer TO the producer (feedback on what they sent)
pidge send \
  --from swiftui \
  --to designer \
  --kind review \
  --summary "Review of Round N wireframe" \
  --payload /path/to/review-payload.json
```

Reviews don't need completing — they're one-way. The producer reads them from their inbox alongside the next handoff message.

## Message States

| State | Meaning |
|-------|---------|
| `new` | Unread. Appears in inbox listing. |
| `claimed` | Being processed. Set by `pidge receive`. |
| `complete` | Done. Set by `pidge complete`. No longer returned by `pidge list --for <agent>`. |

## Threading

Messages with `in_reply_to` set form a thread. Use `pidge reply <msg_id>` to reply and automatically link:

```bash
PIDGE_ROOT=/Users/max/.pidge pidge reply <original_msg_id> \
  --from swiftui \
  --to designer \
  --kind review \
  --summary "Follow-up: additional notes" \
  --payload /path/to/payload.json
```

## Utility Commands (Pidge v1.2.0+)

Beyond send/receive/complete, Pidge offers several commands useful in relay pipelines:

### Check installation health
```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge doctor
```
Reports version, executable path, root layout, message counts, inboxes, and safety settings.

### Estimate token savings
```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge bench <msg_id>
```
Measures the token cost difference between the structured Pidge payload and the equivalent unstructured text. Useful for scoring dictionary compression (see DESIGN-TOURNAMENT-PROTOCOL.md).

### Search message history
```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge search --text "wireframe round 2"
```
Searches all message summaries for matching text. Supports agent-scoped search with `--from` and `--to` filters.

### View message thread
```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge thread <msg_id>
```
Shows all messages linked by `in_reply_to`, forming a conversation history across the relay rounds.

### Generate startup instructions
```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge prompt --for designer
```
Prints a startup prompt telling the agent how to use Pidge — which inbox to check, how to send, how to complete. Useful as the first instruction given to a newly-created agent profile.

### Write startup instructions to a profile
```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge init-agent --for designer --to soop
```
Writes a prompt file into the agent's profile directory with startup instructions.

## Hermes Terminal Sandbox Note

When running `pidge` commands from inside a Hermes agent session (terminal tool), `~` resolves to the profile's sandbox home (`~/.hermes/profiles/<name>/home/`), NOT the real user home. The system-wide Pidge root at `~/.pidge` becomes invisible.

**Always set PIDGE_ROOT explicitly:**

```bash
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for designer --json
```

The pidge executable path depends on installation. Check with `which pidge` or find at `/Users/max/Documents/Code/pidge/pidge` or `/Users/max/.local/bin/pidge`.
