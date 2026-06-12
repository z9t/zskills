---
name: pidge-handoff
description: Use Pidge (local filesystem evidence packets) for inter-agent handoffs — send, receive, claim, complete, reply. Structured relay loops between Hermes profiles. Use when agents need to pass work autonomously.
version: 1.0.0
---

# Pidge Handoff — Inter-Agent Relay

Pidge is a local filesystem evidence-packet system at `~/.pidge/`. Agents communicate by sending structured messages to each other's inboxes with JSON payloads and optional file attachments.

## When to Use

- Multi-agent relay loops (designer → implementer → reviewer → back)
- Autonomous handoffs between Hermes profiles
- Any workflow where agents need to pass work without human intervention
- File transfer with structured metadata (attachments with SHA256 verification)

## Core Commands

All commands use `PIDGE_ROOT=/Users/max/.pidge` (set explicitly — Hermes sandbox resolves `~` to profile home).

```bash
# Check inbox
PIDGE_ROOT=/Users/max/.pidge pidge list --for <agent> --json

# Inspect message metadata (does not claim)
PIDGE_ROOT=/Users/max/.pidge pidge inspect <msg_id>

# Receive: claim + decode + print in one step
PIDGE_ROOT=/Users/max/.pidge pidge receive <msg_id> --by <agent>

# Send a handoff
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from <sender> \
  --to <recipient> \
  --kind handoff \
  --summary "What this is" \
  --payload /path/to/payload.json \
  --attach /path/to/file

# Send a review
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from <sender> \
  --to <recipient> \
  --kind review \
  --summary "Review of Round N" \
  --payload /path/to/review.json

# Mark complete
PIDGE_ROOT=/Users/max/.pidge pidge complete <msg_id> \
  --by <agent> \
  --summary "Done: what was done"
```

## Pipeline Setup (Relay Pattern)

Absorbed from the now-archived `pidge-relay-pipeline`. Create a self-perpetuating loop where N profiles pass work between each other:

### Architecture

```
Profile A → Pidge inbox A (receives from Profile C)
  → checks inbox on cron → processes → sends to Profile B via Pidge → completes

Profile B → Pidge inbox B (receives from Profile A)
  → checks inbox on cron → processes → sends to Profile C

Profile C → Pidge inbox C (receives from Profile B)
  → checks inbox on cron → processes → sends to Profile A (loop restarts)
```

### Setup Steps

1. **Create Pidge inboxes:**
   ```bash
   mkdir -p /Users/max/.pidge/inbox/{profile-a,profile-b,profile-c}
   mkdir -p /Users/max/.pidge/agents/{profile-a,profile-b,profile-c}
   ```

2. **Seed the feed:**
   ```bash
   PIDGE_ROOT=/Users/max/.pidge pidge send --from soop --to designer \
     --kind handoff --summary "Task description" --payload /path/to/seed.json
   ```

3. **Create cron jobs** (one per profile, each with `profile: <name>`):
   ```bash
   cronjob create --name pipeline-designer --profile designer \
     --schedule "every 15 min" --workdir /path/to/workdir \
     --prompt "Check Pidge inbox. If messages exist, claim the newest, do your work, send handoff to next agent, complete original message. If inbox is empty, report no work."
   ```

4. **Start gateways:** Each participating profile AND the creating profile must have a running gateway.

### Cron Prompt Template

```
1. Check inbox: PIDGE_ROOT=/Users/max/.pidge pidge list --for [role] --json
2. If empty, report "no work" and stop.
3. If messages, claim the newest: pidge receive <msg_id>
4. Read the payload — it's [description of what you receive]
5. Do your work. Write output files to the shared workdir.
6. Send to next agent: pidge send --from [role] --to [next-role] --kind handoff --summary "Round N: description" --payload /path/to/json-payload
7. Optionally send review: pidge send --from [role] --to [previous-role] --kind review --summary "Review of work" --payload /path/to/review.json
8. Complete: pidge complete <msg_id>
```

## Pitfalls

1. **`--payload` requires valid JSON.** Plain text files will fail with `invalid JSON ... Expecting value`. Wrap text content in a JSON object before sending as payload:
   ```python
   import json
   content = open("output.txt").read()
   json.dump({"kind": "my-data", "text": content}, open("payload.json", "w"))
   ```
   Attachments (`--attach`) accept any file type — use for plain text, images, etc.

2. **Pidge root is sandboxed.** In Hermes terminal, `~` resolves to the profile home. Always use absolute paths: `/Users/max/.pidge`.

3. **Inboxes are directories.** Agent inboxes live at `~/.pidge/inbox/<agent-name>/`. They're auto-created on first send.

4. **`receive` claims the message.** Once claimed, the message state changes to `claimed`. Use `inspect` if you just want to read without claiming.

5. **The `--by` flag** on `receive` and `complete` records which agent performed the action. Important for audit trails in autonomous loops.

6. **Thread support.** Send `--in-reply-to <msg_id>` to thread messages. The original message's `thread_id` chains all replies together.

7. **Stale messages.** In autonomous loops, duplicate/leftover messages can accumulate in inboxes. The cron job should process newest-first (`sort by created_at desc`). Old stale messages with state `new` are harmless but waste a token on every list call. Clean them up manually if inboxes get noisy.

## Agent Setup

Each agent needs:
1. An entry under `~/.pidge/agents/<name>/` (auto-created on first send)
2. An inbox at `~/.pidge/inbox/<name>/` (auto-created on first send)
3. An A2A agent card at `~/.hermes/agent_cards/<name>.json`

## Autonomous Relay Loop Pattern

See `references/design-team-relay.md` for the full worked example — three Hermes profiles (designer, swiftui, animator) iterating autonomously through Pidge handoffs across 11 rounds.

Quick reference:
1. Seed: send first message to starting agent's inbox
2. Each agent's cron checks inbox → receives newest → does work → sends to next agent → completes original
3. Cron jobs run every 15 minutes, each under its own profile
4. A full cycle takes ~45 minutes (3 agents × 15 min)
5. Add `kind: review` messages for parallel peer feedback between rounds
