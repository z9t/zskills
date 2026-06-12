# Gemma daemon importlib/transformers deadlock failure

Observed during a delegated task session on macOS host `/Users/max`.

## Symptom

`send gemma "..."` returned a queued task ID, but the task stayed in `~/.config/z9t/gemma/queue.jsonl`. `status.json` was stale and still showed an old timestamp. `results.jsonl` and `escalations.jsonl` had no record for the new task.

`gemma-status` was not on PATH. `launchctl start z9t.gemma.daemon` briefly spawned `/Users/max/.config/z9t/gemma/daemon.py`, then the process exited.

`~/.config/z9t/gemma/daemon.err` tail:

```text
Traceback (most recent call last):
  File "/Users/max/.config/z9t/gemma/daemon.py", line 273, in <module>
    GemmaDaemon().start()
  File "/Users/max/.config/z9t/gemma/daemon.py", line 97, in __init__
    from worker import GemmaWorker
  File "/Users/max/.config/z9t/gemma/worker.py", line 13, in <module>
    from mlx_vlm import load, generate, stream_generate
  ...
  File "/Users/max/miniconda3/envs/data/lib/python3.11/importlib/metadata/__init__.py", line 1075, in packages_distributions
    for pkg in _top_level_declared(dist) or _top_level_inferred(dist):
  ...
OSError: [Errno 11] Resource deadlock avoided
```

## Handling pattern

1. Treat `send gemma` as queue-only, not proof of execution.
2. Check `status.json` mtime, process list, `queue.jsonl`, `results.jsonl`, `escalations.jsonl`, `stream.log`, and `daemon.err`.
3. Retry the launch once after checking for heavy RAM jobs.
4. If the same importlib/transformers deadlock repeats, stop waiting/re-queuing. Escalate to Hermes and either complete the user task directly or clearly report Gemma unavailable.

## Useful probe

```bash
ps -ef | grep -i '[g]emma\|mlx-vlm\|daemon.py' || true
python3 - <<'PY'
import json, datetime
from pathlib import Path
base=Path.home()/'.config/z9t/gemma'
for name in ['status.json','queue.jsonl','results.jsonl','escalations.jsonl','daemon.err','stream.log']:
    p=base/name
    print(f'--- {name} ---')
    if not p.exists(): print('missing'); continue
    if name == 'status.json':
        print(p.read_text())
        print('mtime', datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat())
    elif name.endswith('.jsonl'):
        print('\n'.join(p.read_text().splitlines()[-5:]))
    else:
        print('\n'.join(p.read_text(errors='ignore').splitlines()[-40:]))
PY
```
