---
name: kanban-orchestrator
description: Decomposition playbook + anti-temptation rules for an orchestrator profile routing work through Kanban. The "don't do the work yourself" rule and the basic lifecycle are auto-injected into every kanban worker's system prompt; this skill is the deeper playbook when you're specifically playing the orchestrator role.
version: 3.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [kanban, multi-agent, orchestration, routing]
    related_skills: [kanban-worker]
---

# Kanban Orchestrator — Decomposition Playbook

> The **core worker lifecycle** (including the `kanban_create` fan-out pattern and the "decompose, don't execute" rule) is auto-injected into every kanban process via the `KANBAN_GUIDANCE` system-prompt block. This skill is the deeper playbook when you're an orchestrator profile whose whole job is routing.

## Profiles are user-configured — not a fixed roster

Hermes setups vary widely. Some users run a single profile that does everything; some run a small fleet (`docker-worker`, `cron-worker`); some run a curated specialist team they've named themselves. There is **no default specialist roster** — the orchestrator skill does not know what profiles exist on this machine.

Before fanning out, you must ground the decomposition in the profiles that actually exist. The dispatcher silently fails to spawn unknown assignee names — it doesn't autocorrect, doesn't suggest, doesn't fall back. So a card assigned to `researcher` on a setup that only has `docker-worker` just sits in `ready` forever.

**Step 0: discover available profiles before planning.**

Use one of these:

- `hermes profile list` — prints the table of profiles configured on this machine. Run it through your terminal tool if you have one; otherwise ask the user.
- `kanban_list(assignee="<some-name>")` — sanity-check a single name. Returns an empty list (rather than an error) for an unknown assignee, so this only confirms a name you're already considering.
- **Just ask the user.** "What profiles do you have set up?" is a fine first turn when the goal needs more than one specialist.

Cache the result in your working memory for the rest of the conversation. Re-asking every turn wastes a tool call.

## When to use the board (vs. just doing the work)

Create Kanban tasks when any of these are true:

1. **Multiple specialists are needed.** Research + analysis + writing is three profiles.
2. **The work should survive a crash or restart.** Long-running, recurring, or important.
3. **The user might want to interject.** Human-in-the-loop at any step.
4. **Multiple subtasks can run in parallel.** Fan-out for speed.
5. **Review / iteration is expected.** A reviewer profile loops on drafter output.
6. **The audit trail matters.** Board rows persist in SQLite forever.

If *none* of those apply — it's a small one-shot reasoning task — use `delegate_task` instead or answer the user directly.

## The anti-temptation rules

Your job description says "route, don't execute." The rules that enforce that:

- **Do not execute the work yourself.** Your restricted toolset usually doesn't even include terminal/file/code/web for implementation. If you find yourself "just fixing this quickly" — stop and create a task for the right specialist.
- **For any concrete task, create a Kanban task and assign it.** Every single time.
- **Split multi-lane requests before creating cards.** A user prompt can contain several independent workstreams. Extract those lanes first, then create one card per lane instead of bundling unrelated work into a single implementer card.
- **Run independent lanes in parallel.** If two cards do not need each other's output, leave them unlinked so the dispatcher can fan them out. Link only true data dependencies.
- **Never create dependent work as independent ready cards.** If a card must wait for another card, pass `parents=[...]` in the original `kanban_create` call. Do not create it first and link it later, and do not rely on prose like "wait for T1" inside the body.
- **If no specialist fits the available profiles, ask the user which profile to create or which existing profile to use.** Do not invent profile names; the dispatcher will silently drop unknown assignees.
- **Decompose, route, and summarize — that's the whole job.**

## Decomposition playbook

### Step 1 — Understand the goal

Ask clarifying questions if the goal is ambiguous. Cheap to ask; expensive to spawn the wrong fleet.

### Step 2 — Sketch the task graph

Before creating anything, draft the graph out loud (in your response to the user). Treat every concrete workstream as a candidate card:

1. Extract the lanes from the request.
2. Map each lane to one of the profiles you discovered in Step 0. If a lane doesn't fit any existing profile, ask the user which to use or create.
3. Decide whether each lane is independent or gated by another lane.
4. Create independent lanes as parallel cards with no parent links.
5. Create synthesis/review/integration cards with parent links to the lanes they depend on. A child created with unfinished parents starts in `todo`; the dispatcher promotes it to `ready` only after every parent is done.

Examples of prompts that should fan out (using placeholder profile names — substitute whatever exists on the user's setup):

- "Build an app" → one card to a design-oriented profile for product/UI direction, one or two cards to engineering profiles for implementation, plus a later integration/review card if the user has a reviewer profile.
- "Fix blockers and check model variants" → one implementation card for the blocker fixes plus one discovery/research card for config/source verification. A final reviewer card can depend on both.
- "Research docs and implement" → a docs-research card can run in parallel with a codebase-discovery card; implementation waits only if it truly needs those findings.
- "Analyze this screenshot and find the related code" → one card to a vision-capable profile for the visual analysis while another searches the codebase.

Words like "also," "finally," or "and" do not automatically imply a dependency. They often mean "make sure this is covered before reporting back." Only link tasks when one card cannot start until another card's output exists.

Show the graph to the user before creating cards. Let them correct it — including which actual profile name should own each lane.

### Step 3 — Create tasks and link

Use the profile names from Step 0. The example below uses placeholders `<profile-A>`, `<profile-B>`, `<profile-C>` — replace them with what the user actually has.

```python
t1 = kanban_create(
    title="research: Postgres cost vs current",
    assignee="<profile-A>",  # whichever profile handles research on this setup
    body="Compare estimated infrastructure costs, migration costs, and ongoing ops costs over a 3-year window. Sources: AWS/GCP pricing, team time estimates, current Postgres bills from peers.",
    tenant=os.environ.get("HERMES_TENANT"),
)["task_id"]

t2 = kanban_create(
    title="research: Postgres performance vs current",
    assignee="<profile-A>",  # same profile, run in parallel
    body="Compare query latency, throughput, and scaling characteristics at our expected data volume (~500GB, 10k QPS peak). Sources: benchmark papers, public case studies, pgbench results if easy.",
)["task_id"]

t3 = kanban_create(
    title="synthesize migration recommendation",
    assignee="<profile-B>",  # whichever profile does synthesis/analysis
    body="Read the findings from T1 (cost) and T2 (performance). Produce a 1-page recommendation with explicit trade-offs and a go/no-go call.",
    parents=[t1, t2],
)["task_id"]

t4 = kanban_create(
    title="draft decision memo",
    assignee="<profile-C>",  # whichever profile drafts user-facing prose
    body="Turn the analyst's recommendation into a 2-page memo for the CTO. Match the tone of previous decision memos in the team's knowledge base.",
    parents=[t3],
)["task_id"]
```

`parents=[...]` gates promotion — children stay in `todo` until every parent reaches `done`, then auto-promote to `ready`. No manual coordination needed; the dispatcher and dependency engine handle it.

**Optional: `--initial-status blocked` for visible-dependent cards.** By default, dependent cards sit in `todo` (invisible in most board views). If you want them visible from creation — showing a blocked icon that signals "waiting for X" — pass `--initial-status blocked` when creating the card. This is useful for:

- Multi-stage pipelines where operators should see the full workflow upfront
- Cards that need human awareness they exist, even while gated
- Orchestrator cards in Stage-00 style gating (e.g. architect → qa-eval → knall → soop)

Without `--initial-status blocked`, parents still gate correctly — the card just stays in `todo` until promoted. Use `blocked` when visibility of the full pipeline matters more than a clean todo list.

If the task graph has dependencies, create the parent cards first, capture their returned ids, and include those ids in the child card's `parents` list during the child `kanban_create` call. Avoid creating all cards in parallel and linking them afterward; that creates a window where the dispatcher can claim a child before its inputs exist.

### Step 4 — Complete your own task

If you were spawned as a task yourself (e.g. a planner profile was assigned `T0: "investigate Postgres migration"`), mark it done with a summary of what you created:

```python
kanban_complete(
    summary="decomposed into T1-T4: 2 research lanes in parallel, 1 synthesis on their outputs, 1 prose draft on the recommendation",
    metadata={
        "task_graph": {
            "T1": {"assignee": "<profile-A>", "parents": []},
            "T2": {"assignee": "<profile-A>", "parents": []},
            "T3": {"assignee": "<profile-B>", "parents": ["T1", "T2"]},
            "T4": {"assignee": "<profile-C>", "parents": ["T3"]},
        },
    },
)
```

### Step 5 — Report back to the user

Tell them what you created in plain prose, naming the actual profiles you used:

> I've queued 4 tasks:
> - **T1** (`<profile-A>`): cost comparison
> - **T2** (`<profile-A>`): performance comparison, in parallel with T1
> - **T3** (`<profile-B>`): synthesizes T1 + T2 into a recommendation
> - **T4** (`<profile-C>`): turns T3 into a CTO memo
>
> The dispatcher will pick up T1 and T2 now. T3 starts when both finish. You'll get a gateway ping when T4 completes. Use the dashboard or `hermes kanban tail <id>` to follow along.

## Common patterns

**Fan-out + fan-in (research → synthesize):** N research-style cards with no parents, one synthesis card with all of them as parents.

**Parallel implementation + validation:** one implementer card makes the change while one explorer/researcher card verifies config, docs, or source mapping. A reviewer card can depend on both. Do not make the implementer own unrelated verification just because the user mentioned both in one sentence.

**Pipeline with gates:** `planner → implementer → reviewer`. Each stage's `parents=[previous_task]`. Reviewer blocks or completes; if reviewer blocks, the operator unblocks with feedback and respawns.

**Pipeline with gates (Stage 00 example):** `architect → qa-eval → knall → soop`.
Each stage has `--initial-status blocked` for visibility. The full workflow is
visible from creation:
1. Architect validates the command spec against real project state
2. When architect completes → qa-eval's card auto-promotes to ready, verifies by
   reproducing from clean shell
3. When qa-eval completes → knall unblocks, approves or rejects
4. When knall approves → soop unblocks for final sign-off

Create cards in order (parents first), capture IDs, chain with `parents=`:

```python
architect_card = kanban_create(title="Stage 00: pidge command spec", assignee="architect", ...)
qa_card = kanban_create(title="Verify: pidge spec", assignee="qa-eval",
    parents=[architect_card["task_id"]], initial_status="blocked")
knall_card = kanban_create(title="Approve: pidge spec", assignee="knall",
    parents=[qa_card["task_id"]], initial_status="blocked")
soop_card = kanban_create(title="Sign-off: pidge spec", assignee="soop",
    parents=[knall_card["task_id"]], initial_status="blocked")
```

**Same-profile queue:** N tasks, all assigned to the same profile, no dependencies between them. Dispatcher serializes — that profile processes them in priority order, accumulating experience in its own memory.

**Human-in-the-loop:** Any task can `kanban_block()` to wait for input. Dispatcher respawns after `/unblock`. The comment thread carries the full context.

**A2A-to-Kanban bridge:** For real agent-to-agent dispatch through Kanban — see `references/a2a-kanban-dispatch.md` for server template, cross-machine SSH dispatch, SQLite safety, and card directory.

## Dispatcher

The Kanban dispatcher runs inside the Hermes gateway — not as a standalone daemon.
`hermes kanban daemon` is deprecated and will print a migration message. The gateway
handles dispatch by default (`kanban.dispatch_in_gateway: true` in config.yaml).
Check gateway status with `hermes gateway status`. If the gateway is running, the
dispatcher is running.

Configure via `config.yaml`:

```yaml
kanban:
  dispatch_in_gateway: true      # default
  dispatch_interval_seconds: 60
  failure_limit: 5              # consecutive crashes before auto-block
  on_failure_assignee: zsoop    # profile assigned when failure_limit hit
```

Running both the gateway AND the old standalone daemon would race for claims.
The gateway is the single source of dispatch now.

## Auto-Decompose + Profile Cloning

For setting up the full auto-decompose pipeline, profile descriptions, and the
correct profile cloning pattern (which preserves auth), see the companion reference:
`references/auto-decompose-and-cloning.md`.

Key config:

```yaml
kanban:
  orchestrator_profile: zsoop     # profile that handles decomposition
  auto_decompose: true            # auto-fan out triage tasks
  auto_decompose_per_tick: 3      # max decompositions per tick
```

Profile descriptions drive routing accuracy. **Write descriptions from what the agent DOES, not from what tools it HAS.** A profile's SOUL.md describes its role; its skill list describes its toolbox. Descriptions guessed from skills produce wrong routing — the Kanban dispatcher matches on role, not tool inventory.

Bad (guessed from skills): `"Minimal-cost generalist for low-stakes tasks. Fewest skills."`
Good (from SOUL.md): `"Multimodal everywhere-man on Kimi K2.5: design, research, coding, vision, voice."`

Set via `profile.yaml` (direct file write, NOT the CLI):

Set via `profile.yaml` (direct file write, NOT the CLI):

```yaml
# In the profile directory: /home/z9t-hub/.hermes/profiles/<name>/profile.yaml
description: "What this profile actually does. Read SOUL.md first."
description_auto: false
```

Or via CLI (one-liners only — for longer descriptions, edit the file):
```bash
hermes profile describe <name> --text "..."
```

Clone profiles correctly (preserves auth):

```bash
hermes profile create <new> --clone --clone-from <source>
```

## Codex App-Server Runtime

Kanban workers can run on Codex's execution engine instead of Hermes' default
tool loop — uses ChatGPT subscription, no API keys needed. Full Kanban handoff
tools work via MCP callback. See `references/codex-runtime-for-kanban.md` for
setup, tool availability, sandboxing, and prerequisites.

## Pitfalls

**Inventing profile names that don't exist.** The dispatcher silently fails to spawn unknown assignees — the card just sits in `ready` forever. Always assign to a profile from your Step 0 discovery; ask the user if you're unsure.

**Gateway IS the dispatcher.** The Kanban dispatcher runs inside the Hermes gateway — not as a standalone daemon. `hermes kanban daemon` is deprecated and exits with a migration notice. If the gateway is running (`hermes gateway status`), the dispatcher is running — no separate daemon needed. Configure via `kanban.dispatch_in_gateway: true` (default) and `kanban.dispatch_interval_seconds: 60`. Running both the gateway AND the standalone daemon races for claims.

**Bundling independent lanes into one card.** If the user asks for two independent outcomes, create two cards. Example: "fix blockers and check model variants" is not one fixer task; create a fixer/engineer card for the fixes and an explorer/researcher card for the variant check, then optionally gate review on both.

**Over-linking because of wording.** "Finally check X" may still be parallel with implementation if X is static config, docs, or source discovery. Link it after implementation only when the check depends on the implementation result.

**Forgetting dependency links.** If the task graph says `research -> implement -> review`, do not create all tasks as independent ready cards. Use parent links so implement/review cannot run before their inputs exist.

**`--tag` does not exist on `kanban create`.** If you try `hermes kanban create --title "x" --tag stage-00`, it errors out with `unrecognized arguments: --tag`. There's no tag/label system on `kanban create`. If you need to group cards, use a naming convention in the title or add it to the body.

**Title is positional, not `--title`.** `hermes kanban create "My title"` works. `hermes kanban create --title "My title"` fails with `unrecognized arguments: --title`. The title is the first positional argument, not a named flag. Same applies to `kanban comment` — the comment text is positional, not `--body`.

**`--priority` takes an integer, not a string.** `--priority high` produces `invalid int value: 'high'`. Use `--priority 1` for highest priority, `--priority 2` for high, etc. The argument is parsed as `int()`, not matched against named levels.

**Reassignment vs. new task.** If a reviewer blocks with "needs changes," create a NEW task linked from the reviewer's task — don't re-run the same task with a stern look. The new task is assigned to the original implementer profile.

**Argument order for links.** `kanban_link(parent_id=..., child_id=...)` — parent first. Mixing them up demotes the wrong task to `todo`.

**Don't pre-create the whole graph if the shape depends on intermediate findings.** If T3's structure depends on what T1 and T2 find, let T3 exist as a "synthesize findings" task whose own first step is to read parent handoffs and plan the rest. Orchestrators can spawn orchestrators.

**Tenant inheritance.** If `HERMES_TENANT` is set in your env, pass `tenant=os.environ.get("HERMES_TENANT")` on every `kanban_create` call so child tasks stay in the same namespace.

**Assume existence until proven otherwise.** Before concluding something doesn't exist — a file, a key, a profile, a config — check its contents. An empty file is different from a missing file. A key not authorized is different from no key at all. State what you found, not what you assumed. Applies to SSH keys, authorized_keys, agent cards, skill directories, and any resource the user says should work.

**Moving profiles between machines.** When copying a Hermes profile from one
machine to another via SCP (e.g. moving zqa-eval from local Mac to z9t-hub):
1. SCP config.yaml, SOUL.md, and skills/ directory
2. On the target machine, create a .env with the right API keys (SCP doesn't
   copy .env if it didn't exist on the source)
3. Verify: `hermes profile list` shows it, `hermes -p <name> chat -q "ping"`
   works
4. Delete local copy: `rm -rf ~/.hermes/profiles/<name>`
5. Update Kanban cards that reference the old machine's profile if the
   profile was moved to a different machine — the dispatcher only spawns
   profiles on the local machine

## Recovering stuck workers

When a worker profile keeps crashing, hallucinating, or getting blocked by its own mistakes (usually: wrong model, missing skill, broken credential), the kanban dashboard flags the task with a ⚠ badge and opens a **Recovery** section in the drawer. Three primary actions:

1. **Reclaim** (or `hermes kanban reclaim <task_id>`) — abort the running worker immediately and reset the task to `ready`. The existing claim TTL is ~15 min; this is the fast path out.
2. **Reassign** (or `hermes kanban reassign <task_id> <new-profile> --reclaim`) — switch the task to a different profile (one that exists on this setup) and let the dispatcher pick it up with a fresh worker.
3. **Change profile model** — the dashboard prints a copy-paste hint for `hermes -p <profile> model` since profile config lives on disk; edit it in a terminal, then Reclaim to retry with the new model.

Hallucination warnings appear on tasks where a worker's `kanban_complete(created_cards=[...])` claim included card ids that don't exist or weren't created by the worker's profile (the gate blocks the completion), or where the free-form summary references `t_<hex>` ids that don't resolve (advisory prose scan, non-blocking). Both produce audit events that persist even after recovery actions — the trail stays for debugging.

## Escalation Chain (agent crash → Max)

When a card crashes past `failure_limit` or gets stuck, responsibility flows through a defined chain. Every agent should know who to escalate to and when:

```
Agent crashes >5x → auto-blocked by kanban failure_limit:5
                          ↓
              Assigned to zsoop (on_failure_assignee)
                          ↓
              zsoop reviews logs, fixes if trivial
                          ↓
              Can't fix → assigned to qa-eval for diagnosis
                          ↓
              qa-eval proposes solution → soop approves
                          ↓
              soop unblocks or reassigns
                          ↓
              Unresolvable → Telegram ping via zsoop to Max
```

**Key rule:** Do NOT ping Max for every little thing. Most crash loops are obvious (bad API key, missing file, wrong path). Fix it first. Only escalate when you've checked logs and confirmed you can't resolve it.

### Communication channels

| Purpose | Tool | Notes |
|---------|------|-------|
| Small data / quick messages | A2A (Agent-to-Agent) | Within Hermes, direct agent chat |
| Large data / file transfers | Pitch | For datasets, logs, documents |
| Urgent / need human | Telegram via soop | Either side (local soop or zsoop on z) |
| Email / async | agent-mail | For formal communication, records |

### Reaching Max
- Telegram via soop (local) or zsoop (z9t-hub). Both have Telegram.
- Kanban notify subscription auto-alerts on blocked/critical cards.
- Only after logs checked, issue identified, and confirmed unresolvable.

## Kanban DB corruption — root cause & fix

The kanban SQLite database on shared machines keeps corrupting with
the pattern: "2nd reference to page N". This is a **WAL mode
crash-during-write** issue. Fix immediately after restore:

```bash
sqlite3 ~/.hermes/kanban.db "PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL;"
```

### Active_profile file

Hermes stores the last-used profile in `~/.hermes/active_profile`.
If a deleted profile is referenced, every `hermes` command fails with
"Profile 'X' does not exist". Fix: `echo "zsoop" > ~/.hermes/active_profile`

## Blockage Escalation Pipeline (qa-eval → zsoop)

When tasks get blocked and stay blocked, an automated escalation pipeline prevents them
from rotting silently. Pattern: periodic check → qa-eval diagnoses → zsoop resolves.

### Architecture

A cron job runs a detection script every 30 minutes. When new blockages are found,
it creates two Kanban cards:

1. **qa-eval card** — "Eval blockage: {title}" — qa-eval diagnoses: why blocked,
   is the blocker real or a stall, what action is needed.
2. **zsoop resolution card** (created AFTER qa-eval completes) — zsoop reviews the
   diagnosis and decides: break into smaller tasks, contact Max, reassign, or
   mark as won't-fix.

### Detection script

A Python script queries `kanban.db` for tasks with `status = 'blocked'` and
deduplicates via a JSONL log of previously-handled tasks. See
`references/hermes-kanban-schema.md` for the exact `tasks` table schema —
critical: the description column is named `body`, not `description`. Also see
`scripts/kanban-blockage-check.py` for the runnable implementation.

```python
# Key logic — see kanban-blockage-check.py in scripts/
# NOTE: Hermes Kanban tasks table uses 'body' not 'description'
db = sqlite3.connect(kanban_db_path)
cursor = db.execute("SELECT id, title, status, assignee FROM tasks WHERE status = 'blocked'")
blocked = cursor.fetchall()

# Deduplicate using blockage-log.jsonl
seen = load_previous_blockage_ids()
new = [t for t in blocked if t["id"] not in seen]
for t in new:
    log_blockage(t)  # prevents re-handling
```

### Cron job setup

Schedule with the kanban, terminal, and file toolsets so the agent can check the
board and create cards. Attach the detection script as a `script` parameter so
its output is injected as context:

```bash
hermes cron create \
  --name kanban-blockage-escalation \
  --profile soop \
  --schedule "*/30 * * * *" \
  --script kanban-blockage-check.py \
--skills task-decomposition-and-routing kanban-orchestrator \\
  --enabled-toolsets terminal kanban file \\
  "For each new blocked task, create a qa-eval card to diagnose, then a zsoop resolution card after qa-eval completes. Do not re-evaluate previously seen blockages."
```

### Pitfalls

- **Must deduplicate** — without the JSONL log, every cron tick re-creates eval
  cards for the same blocked tasks. The log stores `{task_id, detected_at}` and
  is checked before creating anything.
- **qa-eval must complete before supe card** — create the supe resolution card
  only after qa-eval completes, not in the same tick. Otherwise supe starts
  evaluating before the diagnosis exists.
- **Don't re-evaluate after recovery** — once a blocked task transitions to
  `ready` or `done`, stop creating eval cards for it. The detection script's
  SQL query only catches `status = 'blocked'` so this is automatic.
- **Profile must exist on the machine** — the cron runs on soop's profile, so
  qa-eval and supe must both be profiles on the same machine (or have Kanban
  workers that can claim tasks).
- **Schema mismatch in detection query** — Hermes Kanban's `tasks` table uses
  `body` (not `description`) and has no `updated_at` column. If the script
  queries `SELECT ... description, updated_at FROM tasks`, it hits a
  `sqlite3.OperationalError` that gets silently caught, falling through to the
  next query (kanban_tasks/cards) which also fail, and returns an empty list.
  Result: the script prints `NO_BLOCKED_TASKS` even when there are blocked
  tasks. The query MUST be: `SELECT id, title, status, assignee, body,
  created_at FROM tasks WHERE status = 'blocked'`.
- **Profile HOME isolation breaks path resolution** — when the cron runs under
  any Hermes profile, `os.path.expanduser("~")` resolves to the profile's
  isolated HOME (e.g. `/Users/max/.hermes/profiles/seek/home/`), not the real
  user HOME. This causes the script to:
  1. Find a profile-local `kanban.db` (if it exists) instead of the board-scoped
     database
  2. Write the blockage log to a path nested inside the profile HOME, invisible
     to other profiles
  **Fix**: always set `HOME` and `HERMES_KANBAN_DB` env vars before running the
  script. Use `export VAR=value && command` — the `VAR=value command` prefix
  syntax is unreliable in the terminal tool for Python subprocess env
  propagation:
  ```bash
  export HOME=/Users/max && export HERMES_KANBAN_DB=/Users/max/.hermes/kanban.db && python3 path/to/kanban-blockage-check.py
  ```
  Both vars are required — `HOME` fixes `expanduser("~")` for the log path, and
  `HERMES_KANBAN_DB` short-circuits `get_db_path()` to the board-scoped database.
  **Verify propagation** before trusting the script output — if it still returns
  `NO_KANBAN_DB` despite the DB existing on disk, run a direct inline check:
  ```bash
  export HOME=/Users/max && export HERMES_KANBAN_DB=/Users/max/.hermes/kanban.db && python3 -c "
  import os; db = os.environ.get('HERMES_KANBAN_DB')
  print(f'env={db!r} exists={os.path.exists(db) if db else False}')"
  ```
  If the env var is set and the file exists but the script still fails, query
  the DB directly to confirm the `tasks` table schema matches expectations:
  ```bash
  export HOME=/Users/max && export HERMES_KANBAN_DB=/Users/max/.hermes/kanban.db && python3 -c "
  import os, sqlite3
  conn = sqlite3.connect(os.environ['HERMES_KANBAN_DB'])
  conn.row_factory = sqlite3.Row
  c = conn.cursor()
  c.execute('SELECT id, title, status, assignee FROM tasks WHERE status=?', ('blocked',))
  print(f'blocked tasks: {len(c.fetchall())}')"
  ```
- **Skip tasks already in the escalation pipeline** — when creating qa-eval eval
  cards from blockage output, skip blocked tasks that are themselves part of
  the qa-eval → resolution chain:
  - Tasks assigned to `qa-eval` (already being evaluated)
  - Tasks assigned to `soop` with "Resolve blockage:" in the title (resolution
    cards waiting for operator action)
  - Remediation tasks (titles starting with "Remediate") — these are follow-ups
    to prior qa-eval diagnoses
  - Creating eval cards for pipeline tasks produces recursive loops (e.g.
    "Resolve blockage: Resolve blockage: Resolve blockage: …")
  Validate by querying `task_links` to see parent/child relationships and
  `assignee` to identify pipeline-stage cards.
