# Profile Skill Sync to SkillMD — 2026-05

## Scenario

The user asked to push updated skills to the md server, then provided several source paths from a Hermes `seek` profile:

```text
/Users/max/.hermes/profiles/seek/skills/domain
/Users/max/.hermes/profiles/seek/skills/devops
/Users/max/.hermes/profiles/seek/skills/avoiding-bot-detection
/Users/max/.hermes/profiles/seek/skills/browser-tabs
/Users/max/.hermes/profiles/seek/skills/full-page-screenshots
/Users/max/.hermes/profiles/seek/skills/scraping-javascript-sites
/Users/max/.hermes/profiles/seek/skills/software-development/subagent-driven-development
/Users/max/.hermes/profiles/seek/skills/software-development/systematic-debugging
/Users/max/.hermes/profiles/seek/skills/software-development/test-driven-development
/Users/max/.hermes/profiles/seek/skills/tiered-site-scraping
```

## What Worked

1. Treat category directories as containers and traverse for nested `SKILL.md` files.
2. Index existing SkillMD entries by frontmatter `name` before overwriting.
3. Copy full skill directories, including `references/`, `templates/`, and `scripts/`, while excluding `.DS_Store`, `__pycache__`, and bytecode.
4. Generate `manifest.yaml` for every loadable SkillMD skill. This changed the health catalogue count from 273 to 297 ok entries.
5. Preserve richer existing SkillMD entries when source profile copies are older. In this session, `full-page-screenshots` in SkillMD already had newer a-eyes/manual popup/full-page capture details, so it was not overwritten by the older seek copy.
6. Deploy via:

```sh
cd /Users/max/Code/skillmd
bin/skillmd-health --quiet
bin/skillmd-bp --quiet --write-queue
bash scripts/deploy.sh --restart
```

7. Verify remotely with file existence checks, remote health, and service state:

```sh
ssh Z 'set -euo pipefail
cd /srv/skillmd
for name in hermes-operations kanban-worker full-page-screenshots; do
  test -f "library/skills/$name/manifest.yaml"
  test -f "library/skills/$name/SKILL.md"
done
./bin/skillmd-health --quiet
systemctl is-active skillmd.service
'
```

## Manifest Generation Pattern

Use frontmatter for the name/description/tags where possible. Include every file that should be served:

```yaml
name: skill-name
description: Use when ...
tags:
  - seek
vars: {}
files:
  - source: SKILL.md
    dest: SKILL.md
    mode: 420
    raw: true
  - source: references/example.md
    dest: references/example.md
    mode: 420
    raw: true
  - source: scripts/helper.mjs
    dest: scripts/helper.mjs
    mode: 493
    raw: true
```

## Pitfall Captured

`bin/skillmd-health` only reports loadable entries with manifests. If you copy a directory containing only `SKILL.md`, it can exist on disk but remain invisible to SkillMD. The fix is not a server restart; the fix is adding `manifest.yaml`, then running health and deploy again.
