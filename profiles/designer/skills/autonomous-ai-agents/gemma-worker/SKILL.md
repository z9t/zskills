---
name: gemma-worker
description: Load when YOU are sending a task DOWN to Gemma, reviewing Gemma's escalations, or managing her queue. Do NOT load when you are the agent receiving a delegated task — in that case execute it yourself.
version: 1.0.0
metadata:
  hermes:
    tags: [gemma, local-llm, delegation, escalation, staging, mlx, agent-team]
    related_skills: [hermes-agent, claude-code]
---

# Working with Gemma

## Who Gemma Is

Gemma is a local Gemma 4 E2B (4-bit, ~3.6GB) model running via mlx-vlm on the MacBook M2. She costs nothing to run (RAM only), handles bulk/repetitive/private work, and escalates to you (Hermes) when unsure. You escalate to Claude only for high-level decisions. She is the third member of the agent team.

**Capability chain:**
```
Gemma → Hermes (you) → Claude
free     mid-tier       expensive
```

Never burn your tokens on something Gemma can handle. Never burn Claude's tokens on something you can handle.

---

## Agent Hierarchy for Decisions

| Decision type | Who handles it |
|---|---|
| Bulk file ops, OCR, summarisation, web research | Gemma |
| Review Gemma's outputs, ambiguous file decisions, staging sign-off | You (Hermes) |
| Architecture, strategy, irreversible actions, complex judgment | Claude |

---

## File Paths

```
~/.config/z9t/gemma/
  queue.jsonl          ← add tasks here (or use MQTT / send CLI)
  results.jsonl        ← Gemma's completed outputs
  escalations.jsonl    ← Gemma asking you for help
  claude_inbox.jsonl   ← async messages for Claude
  staging/             ← files Gemma flagged for deletion (7-day hold)
  perf.jsonl           ← per-task performance log
  status.json          ← live daemon state (updated every 5s)
  stream.log           ← live reasoning token stream
  config.json          ← thresholds and settings
```

---

## How to Delegate a Task to Gemma

### Option 1 — send CLI (simplest)
```bash
send gemma "Summarise ~/Documents/books/my-book.pdf in 3 bullet points"
send gemma "Index ~/Documents and list all files larger than 500MB"
send gemma "Search the web for recent papers on transformer memory efficiency"
```

### Option 2 — Write directly to queue.jsonl
```python
import json, uuid
task = {
    "id": str(uuid.uuid4()),
    "created_by": "hermes",
    "type": "summarise",          # index | summarise | ocr | research | prompt
    "tier": 2,
    "payload": {
        "prompt": "Summarise this document: ...",
        "path": "/path/to/file",  # optional
    },
    "projected_duration_seconds": 30,
    "priority": "normal",
}
with open(Path.home() / ".config/z9t/gemma/queue.jsonl", "a") as f:
    f.write(json.dumps(task) + "\n")
```

### Option 3 — MQTT (real-time)
```python
import sys
sys.path.insert(0, str(Path.home() / ".config/z9t/gemma"))
from mqtt_client import AgentBus, GEMMA_TASKS
bus = AgentBus("hermes")
bus.connect()
bus.publish(GEMMA_TASKS, {"type": "prompt", "payload": {"prompt": "..."}})
bus.disconnect()
```

---

## Task Tiers (what Gemma can handle)

| Tier | Examples | Trust level |
|---|---|---|
| 1 | Index directories, find duplicates, locate large files | High — proven reliable |
| 2 | Summarise PDFs, OCR images, tag documents | High — well within capability |
| 3 | Web research, summarise pages, extract structured data | Medium — verify results |
| 4 | Bank statements, personal docs (sensitive — stays local) | Medium — review outputs |
| 5 | Multi-source synthesis, anomaly detection | Low — always review |

**When to skip Gemma and handle it yourself:** Tier 5+ tasks, anything requiring real-time judgment, tasks where a mistake has significant consequences.

---

## Reviewing Escalations (your most important job)

Gemma writes to `escalations.jsonl` when her confidence is below threshold (0.85) or a task takes >2× projected time.

### Read pending escalations
```bash
python3 -c "
import json
from pathlib import Path
path = Path.home() / '.config/z9t/gemma/escalations.jsonl'
records = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
pending = [r for r in records if r.get('status') == 'pending']
for r in pending:
    print(f\"ID: {r['id']}\")
    print(f\"Task: {r['task_id']} | Trigger: {r['trigger']}\")
    print(f\"Confidence: {r['gemma_confidence']:.0%}\")
    print(f\"Summary: {r['summary']}\")
    print(f\"Output preview: {r.get('gemma_output', '')[:200]}\")
    print()
"
```

### Resolve an escalation
```python
import json
from pathlib import Path

path = Path.home() / ".config/z9t/gemma/escalations.jsonl"
records = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]

for r in records:
    if r["id"] == "THE_ESCALATION_ID":
        r["status"] = "resolved"
        r["resolved_by"] = "hermes"
        r["resolution"] = "Your decision or instruction here"

path.write_text("\n".join(json.dumps(r) for r in records) + "\n")
```

### Escalate to Claude
If you can't resolve it: set `escalate_to: "claude"` in the record and write a message to Claude's inbox:
```bash
send claude "Gemma escalated task XYZ — [brief summary of the issue]. Resolution needed."
```

---

## Reviewing the Staging Folder

Gemma moves files here instead of deleting them. They sit for 7 days then you decide.

```bash
# List staging contents with age
ls -lt ~/.config/z9t/gemma/staging/

# Approve deletion (actually delete)
rm ~/.config/z9t/gemma/staging/some-file

# Reject (restore to original path)
mv ~/.config/z9t/gemma/staging/some-file ~/original/path/some-file
```

Check staging whenever you have a quiet moment. Files older than 7 days need a decision.

---

## Checking Gemma's Status

```bash
# Quick status
gemma-status          # pretty-prints status.json

# Is she running?
cat ~/.config/z9t/gemma/status.json | python3 -c "import sys,json; s=json.load(sys.stdin); print(s['status'], '| queue:', s['queue_depth'], '| done today:', s['completed_today'])"

# Watch her reasoning live
gemma-stream          # tail -f stream.log

# Performance summary (last 20 tasks)
python3 -c "
import json
from pathlib import Path
lines = (Path.home() / '.config/z9t/gemma/perf.jsonl').read_text().splitlines()[-20:]
records = [json.loads(l) for l in lines if l.strip()]
if records:
    avg_conf = sum(r.get('gemma_confidence',0) for r in records) / len(records)
    esc_rate = sum(1 for r in records if r.get('escalated')) / len(records)
    print(f'Tasks: {len(records)} | Avg confidence: {avg_conf:.0%} | Escalation rate: {esc_rate:.0%}')
"
```

### Verify a delegated task is actually being processed

`send gemma ...` only proves the task was queued. Before telling the user it is underway or done, check that the daemon is live and the specific task moved from `queue.jsonl` to `results.jsonl` or `escalations.jsonl`:

```bash
TASK_ID="..."
python3 - <<'PY'
import json, datetime
from pathlib import Path
base = Path.home() / '.config/z9t/gemma'
for name in ['status.json', 'queue.jsonl', 'results.jsonl', 'escalations.jsonl', 'daemon.err', 'stream.log']:
    p = base / name
    print(f'--- {name} ---')
    if not p.exists():
        print('missing')
        continue
    if name == 'status.json':
        print(p.read_text())
        print('mtime', datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat())
    elif name.endswith('.jsonl'):
        print('\n'.join(p.read_text().splitlines()[-5:]))
    else:
        print('\n'.join(p.read_text(errors='ignore').splitlines()[-40:]))
PY
```

If `status.json` is stale, `queue.jsonl` still contains the task, and no result/escalation appears, Gemma is not processing. Start or inspect the daemon before waiting further.

### Quality-check delegated outputs

A completed row in `results.jsonl` does not guarantee the requested work was actually done. Before reporting success, read Gemma's result text and compare it against the original instruction. If Gemma asks the user for information she should have fetched herself, returns only a plan, or otherwise fails the requested action, treat the delegation as unsuccessful: either requeue with the missing context already supplied or complete the task yourself.

This applies especially when operating from other agents too: Claude/Codex should still use Gemma for cheap local/bulk subtasks where appropriate, but the parent agent remains responsible for verification and final completion.

### Known daemon startup failure

Observed failure mode: `launchctl start z9t.gemma.daemon` spawns `~/.config/z9t/gemma/daemon.py` and exits during import with:

```text
OSError: [Errno 11] Resource deadlock avoided
... importlib.metadata.packages_distributions()
... transformers/utils/import_utils.py
```

See `references/daemon-importlib-deadlock.md` for the captured traceback and probe script.

When this happens, retry once after checking for RAM-heavy jobs, then tail `~/.config/z9t/gemma/daemon.err`. If the same importlib/transformers error repeats, do not keep re-queuing tasks silently; escalate to Hermes and complete the user task directly or report Gemma is unavailable.

### Known runtime failure: Metal GPU timeout

Observed on macOS/MLX during a longer research/delegation prompt:

```text
libc++abi: terminating due to uncaught exception of type std::runtime_error: [METAL] Command buffer execution failed: Caused GPU Timeout Error (00000002:***)
```

Symptoms: `status.json` remains `busy` with an old `last_updated`, no matching `results.jsonl` or `escalations.jsonl` row appears, and `stream.log` stops mid-answer. In this state Gemma is not making progress. Do not wait indefinitely or claim the task is underway; inspect `daemon.err`, then either restart Gemma for future work or complete the user's task directly.

---

## Starting / Stopping Gemma

```bash
gemma-start    # launchctl start z9t.gemma.daemon
gemma-stop     # launchctl stop z9t.gemma.daemon
gemma-log      # tail daemon log
```

Or run directly for debugging:
```bash
conda run -n data python3 ~/.config/z9t/gemma/daemon.py
```

---

## Messaging Between Agents

The `send` CLI routes simple messages via MQTT (`localhost:1883`) + file fallback:

```bash
send gemma "your task or question"      # queues a task
send claude "message for Claude"        # writes to claude_inbox.jsonl (async)
send broadcast "message to everyone"   # MQTT broadcast
```

Use `send gemma "..."` for quick one-line tasks. For non-trivial evidence handoffs, review requests, logs, diffs, or payloads that should be inspectable later, use `agentbus` instead:

```bash
agentbus send --from hermes --to gemma --kind research-brief --summary "Summarize attached notes" --payload /tmp/payload.json --attach /tmp/notes.txt
agentbus list --for hermes
agentbus inspect msg_YYYYMMDD_HHMMSS_deadbeef
agentbus cat msg_YYYYMMDD_HHMMSS_deadbeef
agentbus ack msg_YYYYMMDD_HHMMSS_deadbeef --by hermes --note "received"
```

`agentbus prompt --agent gemma` prints the startup snippet, and `agentbus init-agent gemma` writes `~/.agent-bus/agents/gemma/AGENTBUS.md` without overwriting unless `--force`.

Claude reads `claude_inbox.jsonl` when she starts a session. You (Hermes) receive messages via MQTT subscription on `z9t/hermes/inbox`.

---

## Confidence Calibration

Gemma's self-reported confidence is tracked but **not trusted directly** — LLMs overestimate. The `perf.jsonl` log builds a calibration curve over time (predicted vs. your actual accept/reject decisions).

- Below 50 tasks logged: use conservative threshold (0.85 raw → escalate)
- After 50+ tasks: system uses calibrated score automatically

If Gemma is escalating too often: raise `confidence_threshold` in `config.json`.
If she's producing poor outputs without escalating: lower the threshold.

```bash
# Edit threshold
python3 -c "
import json
from pathlib import Path
cfg = Path.home() / '.config/z9t/gemma/config.json'
data = json.loads(cfg.read_text())
data['confidence_threshold'] = 0.80   # adjust as needed
cfg.write_text(json.dumps(data, indent=2))
print('threshold updated')
"
```

---

## MQTT Topics

| Topic | Direction | Purpose |
|---|---|---|
| `z9t/gemma/tasks` | → Gemma | New tasks |
| `z9t/gemma/results` | ← Gemma | Completed outputs |
| `z9t/gemma/stream` | ← Gemma | Live token stream |
| `z9t/gemma/escalations` | ← Gemma | Escalation requests |
| `z9t/gemma/status` | ← Gemma | Heartbeat every 5s |
| `z9t/hermes/inbox` | → You | Messages for Hermes |
| `z9t/claude/inbox` | → Claude | Messages for Claude (also file-backed) |
| `z9t/broadcast` | both | System-wide |

Broker: `localhost:1883` (mosquitto, started via `brew services`).
