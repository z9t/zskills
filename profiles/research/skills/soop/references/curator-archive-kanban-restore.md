# Curator archive restore for SOOP Kanban skills

Use when SOOP or another profile suddenly cannot load `kanban-orchestrator`, `kanban-worker`, or another expected workflow skill after a curator consolidation/archive pass.

## Symptom

A Kanban worker crashes before reading the card with an error like:

```text
Error: Unknown skill(s): soop, kanban-orchestrator
```

or SOOP can route only when no forced skills are attached, even though SOOP should own Kanban orchestration.

## Fast path

Do not do a broad filesystem expedition first. Look in the profile's curator archive/backups.

For SOOP:

```sh
PROFILE=/Users/max/.hermes/profiles/soop
SKILLS="$PROFILE/skills"

find "$SKILLS/.curator_backups" -maxdepth 3 -print
find "$SKILLS/.archive" -maxdepth 5 -print
```

The useful backup shape is usually:

```text
$PROFILE/skills/.curator_backups/<timestamp>/skills.tar.gz
$PROFILE/skills/.curator_backups/<timestamp>/manifest.json
```

Search the tarball before extracting:

```sh
BACK="$PROFILE/skills/.curator_backups/2026-06-08T08-34-13Z/skills.tar.gz"
tar -tzf "$BACK" | grep -E '(^|/)kanban-orchestrator(/|$)'
tar -tzf "$BACK" | grep -E '(^|/)kanban-worker(/|$)'
```

Restore one skill:

```sh
TMP=$(mktemp -d)
tar -xzf "$BACK" -C "$TMP" devops/kanban-orchestrator
mkdir -p "$SKILLS/devops"
cp -a "$TMP/devops/kanban-orchestrator" "$SKILLS/devops/"
rm -rf "$TMP"
```

Restore all skills from a curator backup when the user explicitly asks for the whole archive:

```sh
# Make an external backup first. Do not place the archive inside $SKILLS or tar will warn about adding itself.
EXTBACK="$PROFILE/skills-pre-full-curator-restore-clean-$(date +%Y%m%d-%H%M%S).tar.gz"
tar --exclude='.pre-full-curator-restore-*.tar.gz' -czf "$EXTBACK" -C "$SKILLS" .
tar -tzf "$EXTBACK" >/dev/null

# Extract all archived skills back into the live skill tree.
tar -xzf "$BACK" -C "$SKILLS"
```

## Verify through Hermes, not just files

```sh
HERMES_PROFILE=soop hermes skills list | grep -E 'kanban-orchestrator|kanban-worker|task-decomposition'
hermes profile show soop
```

For all profiles:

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
    if 'kanban-worker' not in out:
        missing.append(name)
print('missing=', missing, 'errors=', errors)
PY

HERMES_PROFILE=default hermes skills list | grep -E 'kanban-worker|kanban-orchestrator'
```

## Durable lesson

If the user says a profile "should have" a skill and mentions the curator, trust that as a strong signal. Inspect curator backups first, then restore from the exact backup artifact. Do not replace the profile's specialized skill with a generic umbrella unless the user asks for consolidation.