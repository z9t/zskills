# Kanban skill availability audit across profiles

Use when a Kanban task crashes before startup with `Unknown skill(s): ...`, or when the user asks to ensure all profiles have `kanban-worker` / SOOP has `kanban-orchestrator`.

## Principles

- Kanban `--skill` resolution happens inside the assignee profile.
- A skill present in the current profile may still be missing from the worker's profile.
- For SOOP specifically, `kanban-orchestrator` and `kanban-worker` are expected capabilities.
- For every Kanban assignee profile, `kanban-worker` should be available.

## Audit filesystem presence

```sh
python3 - <<'PY'
from pathlib import Path
root=Path('/Users/max/.hermes/profiles')
profiles=sorted(p for p in root.iterdir() if p.is_dir())
missing=[]; present=[]
for prof in profiles:
    skills=prof/'skills'
    hits=list(skills.glob('**/kanban-worker/SKILL.md')) if skills.exists() else []
    (present if hits else missing).append(prof.name)
print('PRESENT', len(present), ', '.join(present))
print('MISSING', len(missing), ', '.join(missing))
PY
```

## Verify through Hermes per profile

```sh
python3 - <<'PY'
import subprocess, os
from pathlib import Path
profiles=sorted(p.name for p in Path('/Users/max/.hermes/profiles').iterdir() if p.is_dir())
missing=[]; errors=[]
for name in profiles:
    env=os.environ.copy(); env['HERMES_PROFILE']=name
    try:
        out=subprocess.run(['hermes','skills','list'], env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20).stdout
    except Exception as e:
        errors.append((name, repr(e))); continue
    if 'kanban-worker' in out:
        print(f'OK {name}')
    else:
        print(f'MISSING {name}')
        missing.append(name)
print('SUMMARY missing=', missing, 'errors=', errors)
PY
```

## Check default profile separately

The `default` profile can live at `/Users/max/.hermes` rather than under `/Users/max/.hermes/profiles`, so check it separately:

```sh
HERMES_PROFILE=default hermes skills list | grep -E 'kanban-worker|kanban-orchestrator|task-decomposition'
find /Users/max/.hermes/skills -maxdepth 4 \( -path '*/kanban-worker/SKILL.md' -o -path '*/kanban-orchestrator/SKILL.md' \) -print
```

## If missing

Prefer restoring from the affected profile's curator backup before copying from another profile:

```sh
PROFILE=/Users/max/.hermes/profiles/<profile>
find "$PROFILE/skills/.curator_backups" -maxdepth 3 -print
find "$PROFILE/skills/.archive" -maxdepth 5 -print
```

If a known-good backup tar contains the skill, extract the relevant directory into the profile's live `skills/` tree and verify with `HERMES_PROFILE=<profile> hermes skills list`.