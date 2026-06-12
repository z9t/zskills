# SOOP Profile Skill + Identity Maintenance

Use this when SOOP's own profile setup drifts: missing Kanban skills, curator removed important skills, wrong persona/skin text, or profile-local defaults no longer match the intended SOOP role.

## Durable expectations

- Main `soop` is the generic SOOP operations supervisor for Max/org work: intake, routing, decomposition, evidence flow, gates, cadence, and escalation.
- Main `soop` should not carry fictional-character branding or household-specific routing assumptions.
- Dr Tim / household routing should live in a separate SOOP-style profile, not in main `soop`.
- `soop` should retain both `kanban-orchestrator` and `kanban-worker`.
- Worker/specialist profiles should retain `kanban-worker`.

## If a required SOOP skill disappeared

Do not wander the whole filesystem first. Check the profile-local curator record directly:

1. Inspect curator logs:
   - `/Users/max/.hermes/profiles/soop/logs/curator/`
   - Especially `run.json` for `archived`, `deleted`, or `absorbed_into` entries.
2. Inspect curator backups:
   - `/Users/max/.hermes/profiles/soop/skills/.curator_backups/`
   - Backup payload is usually `skills.tar.gz`.
3. List matching archived paths before extracting:
   - `tar -tzf <backup>/skills.tar.gz | grep -E '(^|/)kanban-orchestrator(/|$)'`
   - `tar -tzf <backup>/skills.tar.gz | grep -E '(^|/)kanban-worker(/|$)'`
4. Restore from the backup into the profile-local skills directory.
   - If the user says to restore the full archive, extract all of `skills.tar.gz` into `/Users/max/.hermes/profiles/soop/skills`.
   - Otherwise extract only the missing skill directory.
5. Verify with Hermes, not just filesystem existence:
   - `HERMES_PROFILE=soop hermes skills list | grep -E 'kanban-orchestrator|kanban-worker'`
   - `hermes profile show soop`

## Checking all profiles for Kanban worker

Use filesystem plus Hermes-level verification:

```sh
python3 - <<'PY'
from pathlib import Path
root=Path('/Users/max/.hermes/profiles')
missing=[]
for prof in sorted(p for p in root.iterdir() if p.is_dir()):
    hits=list((prof/'skills').glob('**/kanban-worker/SKILL.md')) if (prof/'skills').exists() else []
    if not hits:
        missing.append(prof.name)
print('missing', missing)
PY

for profile in $(find /Users/max/.hermes/profiles -maxdepth 1 -type d -mindepth 1 -exec basename {} \; | sort); do
  HERMES_PROFILE="$profile" hermes skills list | grep -q 'kanban-worker' || echo "missing $profile"
done

HERMES_PROFILE=default hermes skills list | grep -E 'kanban-worker|kanban-orchestrator'
```

## Identity cleanup rules

When removing old persona/branding from SOOP:

- Update active identity files:
  - `/Users/max/.hermes/profiles/soop/SOUL.md`
  - `/Users/max/.hermes/profiles/soop/skins/*.yaml`
  - `/Users/max/org/profiles/soop/background.md`
  - `/Users/max/org/departments/ops/profiles/soop/README.md`
- Do not rewrite historical sessions, cron outputs, transcripts, or logs just to remove old wording; they are original records.
- Run a targeted grep against active identity/config/skin/org docs, excluding sessions/log archives unless the user explicitly asks to rewrite history.

Targeted check:

```sh
grep -RInE 'Gandalf|You shall not pass|Middle-earth|Moria|Minas Tirith|Dr Tim|\\bClim\\b|\\bEva\\b|\\bCass\\b|household' \
  /Users/max/.hermes/profiles/soop/SOUL.md \
  /Users/max/.hermes/profiles/soop/profile.yaml \
  /Users/max/.hermes/profiles/soop/config.yaml \
  /Users/max/.hermes/profiles/soop/skins \
  /Users/max/org/profiles/soop/background.md \
  /Users/max/org/departments/ops/profiles/soop/README.md \
  2>/dev/null || true
```

## Skin/theme expectations

- Main `soop`: SOOP brown/yellow base when skins are refreshed.
  - butter yellow: `#F6E14A`
  - warm brown: `#2E1A06`
- Department SOOP profiles should keep SOOP brown/yellow dominant and add the department accent as highlight.
- Skin text should be operational and profile-relevant: routing, evidence, gates, handoffs, cadence, blockers.
- Avoid fictional-character labels, quotes, or household-specific text in main `soop` skins.
