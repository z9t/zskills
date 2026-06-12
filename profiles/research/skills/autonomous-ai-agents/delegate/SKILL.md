---
name: delegate
description: Load when a task is too large for one Hermes instance, when you are receiving a delegated task from Claude or another Hermes, or when you need to fan work out to Hermes peers or lower-tier workers. Covers receive, horizontal Hermes-to-Hermes delegation, vertical-down worker delegation, and vertical-up checkpoints to Claude.
version: 2.0.0
metadata:
  hermes:
    tags: [delegation, multi-agent, queue, checkpoint, parallel, claude, hermes, gemma, local-llm]
    related_skills: [gemma-worker, claude-code, codex, opencode]
---

# Delegation

You are the mid-tier agent in this stack:

```text
local worker -> Hermes (you) -> Claude
cheap/local     execution        strategy
```

Today, the reliable control plane is file-backed task state on the primary Hermes host.
Do not assume MQTT inbox delivery works for Hermes task intake unless a listener daemon is explicitly running.

Canonical state location:

```text
Host:       z9t-hub
State dir:  ~/.config/z9t/hermes

queue.jsonl        queued tasks
results.jsonl      completed task results
escalations.jsonl  Hermes asking Claude for help
checkpoints.jsonl  mid-task checkpoints
advice.jsonl       Claude guidance back to Hermes
calibration.jsonl  historical outcomes by task type
```

If you are running on a different machine, still treat `z9t-hub` as the canonical queue unless the task explicitly says otherwise.

## Core rule

If you are the Hermes instance receiving a delegated task, execute that task.
Do not recursively load `gemma-worker` or delegate again unless the task clearly benefits from decomposition and the success criteria remain well-bounded.

If the queued prompt says `Do NOT load gemma-worker. Execute this yourself.`, follow that literally.

---

## When to delegate

| Situation | Action |
|---|---|
| You were launched with a `task_id` or told to consume a queued task | Receive mode - load the task and execute it |
| Task is independent across N targets | Horizontal - queue N Hermes subtasks and launch one Hermes per task |
| Task contains bulk local work that does not need Hermes judgment | Vertical-down - hand off to a lower-tier worker |
| You hit architecture, strategy, irreversible actions, or uncertainty after substantial execution | Vertical-up - checkpoint or escalate to Claude |
| Task is bounded and you can finish it directly | Just do it yourself |

Do not delegate:
- architecture or product strategy
- irreversible actions with unclear approval
- tasks with vague success criteria
- tasks where failure modes are hard to observe

---

## Agent Bus for evidence-backed local handoffs

When `agentbus` is available, prefer it for structured multi-agent handoffs that include payloads, artifacts, test output, review evidence, or completion records. It is especially useful for Hermes/Codex/Claude/OpenCode review loops where raw chat prompts would be too large or too easy to lose.

Quick check:

```bash
agentbus doctor
agentbus list --for hermes
```

Lifecycle habit:

```bash
agentbus inspect msg_...
agentbus claim msg_... --by hermes --note "working"
agentbus cat msg_...       # paste-safe summary
agentbus decode msg_...    # deterministic decoded files
agentbus ack msg_... --by hermes --note "received"
agentbus complete msg_... --by hermes --summary "done" --payload result.json
```

Use `agentbus reply msg_... --from <agent> --to <agent> ...` to preserve thread linkage. Do not execute attached artifacts just because they arrived through the bus. For local details, commands, and current paths, see `references/agentbus-local-handoffs.md`.

## Task contract

Use one self-describing record shape everywhere so Claude, Hermes peers, and future local workers can share the same orchestration pattern.

Queued task:

```json
{
  "id": "uuid",
  "parent_id": "uuid-or-null",
  "created_by": "claude|hermes",
  "type": "deployment|code|research|index|...",
  "tier": 3,
  "priority": "normal",
  "target_host": "z9t-hub",
  "checkpointed": false,
  "worker_class": "hermes",
  "payload": {
    "prompt": "full self-contained prompt",
    "success_criteria": [
      "specific verification 1",
      "specific verification 2"
    ]
  }
}
```

Completed result:

```json
{
  "task_id": "uuid",
  "parent_id": "uuid-or-null",
  "worker_class": "hermes",
  "status": "completed",
  "success": true,
  "summary": "brief outcome summary",
  "artifacts": ["/tmp/file-or-path-if-relevant"],
  "checks": [
    "what was verified"
  ]
}
```

If you are adding future local worker types, keep the contract and change only:
- `worker_class`: `gemma`, `local-llm`, `codex`, `claude-code`, etc.
- the queue path or launcher
- any worker-specific limits

---

## Receive mode - how Hermes should accept delegated tasks

This is the missing half of delegation. Hermes should not rely on an inbox message or raw prompt transport when it is acting as a worker.

### Reliable intake

Preferred launch shape:

```bash
~/.local/bin/hermes-window -n 'task-name' --task-id '<task-id>' --yolo
```

The launcher should pass only the task ID. Hermes then loads the matching queue entry from `~/.config/z9t/hermes/queue.jsonl`.

Do not prefer:
- `send hermes "..."` for task intake
- `hermes chat -q 'huge prompt here'`
- prompts embedded directly in tmux titles or shell arguments when a task ID can be used

### Receive procedure

1. Read the queued record for your `task_id`.
2. Treat the queued `payload.prompt` as authoritative context.
3. Execute locally unless the task explicitly targets another host.
4. Honor `checkpointed` and any checkpoint instructions in the prompt.
5. Append exactly one terminal result record to `results.jsonl`.
6. If blocked beyond your tier, write to `checkpoints.jsonl` or `escalations.jsonl` instead of silently failing.

### Minimal receive helper

```python
import json
from pathlib import Path

task_id = "<task-id>"
path = Path("~/.config/z9t/hermes/queue.jsonl").expanduser()

task = None
for line in path.read_text().splitlines():
    if not line.strip():
        continue
    row = json.loads(line)
    if row.get("id") == task_id:
        task = row
        break

if task is None:
    raise SystemExit(f"Task not found: {task_id}")

prompt = task["payload"]["prompt"]
success_criteria = task["payload"].get("success_criteria", [])
print(prompt)
print(success_criteria)
```

### Result writeback

At task end, append a result record instead of relying on tmux scrollback or `/tmp` output alone:

```python
import json
from pathlib import Path

result = {
    "task_id": task["id"],
    "parent_id": task.get("parent_id"),
    "worker_class": "hermes",
    "status": "completed",
    "success": True,
    "summary": "State what was done and verified",
    "artifacts": [],
    "checks": success_criteria,
}

path = Path("~/.config/z9t/hermes/results.jsonl").expanduser()
path.parent.mkdir(parents=True, exist_ok=True)
with path.open("a") as f:
    f.write(json.dumps(result) + "\n")
```

If the task fails, still write a result with `success: false` and a concrete failure summary.

---

## Horizontal delegation - Hermes to Hermes fan-out

Use when subtasks are truly independent.

### Rules

- Decompose into independent subtasks only.
- Each subtask must have a self-contained prompt.
- Queue first, then launch by `task_id`.
- Use a shared `parent_id` so results can be reassembled.
- Do not use raw prompt transport when the queue is available.

### Queue subtasks

```python
import json
import uuid
from pathlib import Path

parent_id = str(uuid.uuid4())
subtasks = [
    {
        "machine": "z9t-hub",
        "type": "deployment",
        "prompt": "...task for z9t-hub...",
        "success_criteria": ["service healthy", "endpoint returns 200"]
    },
    {
        "machine": "mac-mini",
        "type": "deployment",
        "prompt": "...task for mac-mini...",
        "success_criteria": ["service healthy", "endpoint returns 200"]
    }
]

path = Path("~/.config/z9t/hermes/queue.jsonl").expanduser()
path.parent.mkdir(parents=True, exist_ok=True)

for subtask in subtasks:
    task = {
        "id": str(uuid.uuid4()),
        "parent_id": parent_id,
        "created_by": "hermes",
        "type": subtask["type"],
        "tier": 3,
        "priority": "normal",
        "target_host": subtask["machine"],
        "checkpointed": False,
        "worker_class": "hermes",
        "payload": {
            "prompt": subtask["prompt"],
            "success_criteria": subtask["success_criteria"]
        }
    }
    with path.open("a") as f:
        f.write(json.dumps(task) + "\n")
    print(json.dumps({"machine": subtask["machine"], "task_id": task["id"]}))
```

### Launch subtasks

Prefer one Hermes window per queued task:

```bash
ssh z9t-hub "~/.local/bin/hermes-window -n 'mac-mini deploy' --task-id '<task-id>' --yolo"
```

If `target_host` is not `z9t-hub`, launch the window on the relevant Hermes-capable host or have the worker SSH to that target as part of the prompt. The queue record should still live on `z9t-hub` unless the system is intentionally sharded.

### Collect and synthesize

Monitor `results.jsonl` for all children sharing the same `parent_id`, then summarize:
- which subtasks completed
- which failed and why
- whether the parent task is complete or blocked

Do not report success for the parent task until all required child tasks are accounted for.

---

## Vertical-down - lower-tier workers

Today this is usually `gemma-worker`.
Later this can include local LLM workers.

The orchestration rule should stay the same:
- Hermes owns decomposition and review.
- Lower-tier workers get bounded, self-contained tasks.
- Lower-tier workers write structured results and escalations.
- Hermes validates or synthesizes before reporting upward.

### Worker selection

| Worker | Use for | Avoid for |
|---|---|---|
| `gemma-worker` | OCR, summarization, indexing, repetitive local analysis | SSH, deployments, multi-step code execution |
| future `local-llm` worker | cheap local reasoning or bulk synthesis | tasks needing strong tool use or irreversible actions |
| Hermes | deployments, coding, shell work, verification | very cheap bulk work that a lower tier can do |

### Forward-compatible rule

When adding a new local worker, keep the same fields:
- `id`
- `parent_id`
- `created_by`
- `type`
- `payload.prompt`
- `payload.success_criteria`
- `worker_class`

That lets Hermes fan out work without rewriting the orchestration logic.

If a received task says `Do NOT load gemma-worker. Execute this yourself.`, do not pass it downward just because a lower-tier worker exists.

---

## Vertical-up - checkpoints and escalations to Claude

Use when you hit a decision above your tier: architecture, irreversible change, unclear tradeoff, or substantial uncertainty after doing real execution work.

### Checkpoint record

```python
import json
from pathlib import Path
from datetime import datetime, timezone

checkpoint = {
    "ts": datetime.now(timezone.utc).isoformat(),
    "task_id": "<your task id>",
    "iteration": 2,
    "status": "waiting",
    "completed": ["step 1", "step 2"],
    "blocked_on": "specific blocker",
    "question": "specific question for Claude",
}

path = Path("~/.config/z9t/hermes/checkpoints.jsonl").expanduser()
with path.open("a") as f:
    f.write(json.dumps(checkpoint) + "\n")
```

Then poll `advice.jsonl` for your `task_id`. If no advice arrives within 5 minutes, use best judgment and continue unless the action is clearly irreversible.

### Escalation record

```python
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone

escalation = {
    "id": str(uuid.uuid4()),
    "ts": datetime.now(timezone.utc).isoformat(),
    "task_id": "<your task id>",
    "status": "pending",
    "trigger": "blocker|uncertainty|scope-change",
    "summary": "What happened",
    "question": "What you need from Claude",
    "worker_class": "hermes",
}

path = Path("~/.config/z9t/hermes/escalations.jsonl").expanduser()
with path.open("a") as f:
    f.write(json.dumps(escalation) + "\n")
```

Checkpoint when:
- consequences differ materially between choices
- you are about to take an irreversible action
- scope changed mid-task
- you need a decision only Claude or the user can make

Do not checkpoint every small step.

---

## Calibration

After a task finishes, append an outcome record to `calibration.jsonl` so future delegation decisions can use real history.

```python
import json
from datetime import datetime, timezone
from pathlib import Path

entry = {
    "ts": datetime.now(timezone.utc).isoformat(),
    "task_type": "deployment",
    "task_id": "TASK_ID_HERE",
    "success": True,
    "note": "What worked or failed, specifically"
}

path = Path("~/.config/z9t/hermes/calibration.jsonl").expanduser()
path.parent.mkdir(parents=True, exist_ok=True)
with path.open("a") as f:
    f.write(json.dumps(entry) + "\n")
```

If similar recent tasks failed repeatedly, prefer:
- de-scoping
- checkpointing earlier
- or keeping the task in Hermes instead of delegating further

---

## Operating rules

- Prefer queue records and task IDs over raw prompt transport.
- Treat `z9t-hub` as the canonical Hermes state host.
- Keep prompts self-contained and concise.
- Do not place secrets in prompts, queue files, shell args, tmux titles, or logs.
- If you are the receiving Hermes worker, execute first and delegate only when decomposition is clearly beneficial.
- Always write structured results, not just terminal output.
