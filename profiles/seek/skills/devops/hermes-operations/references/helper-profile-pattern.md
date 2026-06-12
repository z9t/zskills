# Helper Profile Pattern (noelhelp)

## When to use

When a remote agent (on z9t-hub) needs data that lives on a local machine
(media libraries, session files, local-only directories), and you don't want
the remote agent SSH-ing into the local machine for every scan.

## Pattern

Create a lightweight "helper" profile on the local machine whose only job
is mechanical: run scripts, push results to the remote agent. The remote
agent handles judgment and integration.

```
  Local Mac                              Remote (z9t-hub)
  ─────────                              ────────────────
  noelhelp (MiniMax M2.7)                Noel (MiniMax M2.7)
    └─ cron: Sun 4am                       └─ cron: Sun 4:30am
       └─ index-run-all.py                    └─ picks up fresh indexes
          ├─ index-music.py                      from /home/z9t-hub/know/index/
          ├─ index-media.py                      Integrates into master DB
          └─ scp → z9t-hub                       Flags gaps, stale data
```

## Profile design

```
noelhelp/
├── SOUL.md        # "Runs indexers, pushes results. Reports errors via Kanban."
├── config.yaml    # minimax, terminal+file+web tools, no kanban dispatch
└── profile.yaml   # description for delegation discovery
```

### Key config choices

- **No kanban dispatch** (`dispatch_in_gateway: false`) — on-demand only, not
  a background worker picking up Kanban tasks
- **Minimal tools** — terminal + file (+ web for Google Drive). No computer_use,
  no browser.
- **Cheapest reliable model** — MiniMax M2.7. The work is mechanical script
  execution, not reasoning.
- **Script-first** — every scan is a Python script. The helper profile runs
  them; the remote profile reads results.

### SOUL.md essentials

The SOUL should make clear this is a mechanical helper, not a reasoning agent:

> "You run index scripts and push results. Noel handles judgment and
> integration; you handle the repetitive work. Report errors don't fix
> them. Push don't reason."

## Script design

Scripts should be deterministic, output JSON, and live in `~/.hermes/scripts/`:

```
~/.hermes/scripts/
├── index-music.py      # scan Music dirs, output artist/album/format/size JSON
├── index-media.py      # scan books/papers/docs, output file counts/sizes JSON
└── index-run-all.py    # orchestrator: runs all indexers, pushes via scp
```

### Orchestrator script pattern

The orchestrator:
1. Runs each indexer as a subprocess
2. Collects JSON output
3. Writes a master index
4. Pushes individual + master JSONs to remote via scp
5. Reports push errors

```python
def run_indexer(script):
    result = subprocess.run([sys.executable, path], capture_output=True, text=True)
    return json.loads(result.stdout)

def push_to_remote(local_path, remote_target):
    subprocess.run(["scp", local_path, remote_target])
```

## Cron synchronization

Offset the helper's cron BEFORE the remote agent's cron so results are
available when the remote agent checks:

```
Helper: 0 4 * * 0    (Sun 4:00am) — run indexers, push
Remote: 30 4 * * 0   (Sun 4:30am) — pick up fresh index files, integrate
```

30 minutes is generous for script execution + scp transfer.

## Communication

The helper reports errors to the remote profile via Kanban:

```python
# In the cron prompt:
# "If scripts fail, create a Kanban task for Noel with the error details"
```

Don't use A2A or direct messaging — the helper and remote profile may be on
different machines with different Kanban boards. If they share a board (both
profiles on z9t-hub), create tasks on that board.

## When NOT to use

- **When the remote agent CAN reach the data directly.** If z9t-hub
  can SSH into the local machine and has a stable connection, skip the helper
  and let the remote agent run scripts via SSH.
- **For one-off tasks.** The helper pattern pays off when scans repeat on a
  schedule. For a single inventory run, just run the script manually and
  scp the result.
- **When the data is small.** If the data fits in a few KB, skip the helper
  and embed the data in the Kanban task body.

## Variations

### Scout as helper

If you already have a local recon profile (scout), it can serve as the
helper instead of creating a dedicated profile:

```
Scout (local)                          Theo (z9t-hub)
  └─ ssh into Mac Mini                    └─ picks up recon report
     └─ scan music dirs                      └─ integrates into fleet docs
        └─ push JSON to z9t-hub
```

The trade-off: Scout is multi-purpose (recon, maintenance, installs) while
noelhelp is single-purpose (index + push). Multi-purpose is fine for
low-frequency tasks; single-purpose is better when the helper runs on
a tight schedule and you want clear separation of concerns.
