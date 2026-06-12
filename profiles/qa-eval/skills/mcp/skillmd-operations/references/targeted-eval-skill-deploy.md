# Targeted eval/QA skill deploy to SkillMD

Use this reference when the user asks to push a curated set of eval or QA skills to the SkillMD server while also making grouped local/Z backups.

## Situation this pattern solves

A normal `scripts/deploy.sh --restart` is best when the SkillMD repo is clean and local health passes. If the repo already has unrelated dirty state or local full health is blocked by unrelated manifests, a broad deploy risks shipping unrelated changes. In that case, targeted selected-skill rsync is safer.

## Skills copied in the reference session

The eval/QA bundle contained:

- `agent-eval`
- `eval-project`
- `evalstamp`
- `knowall-session-ingest-qa`
- `lesson-extraction-reviewer`
- `qa-eval-kanban-gate`
- `knowall-memory-promotion-policy`
- `project-consolidation-viability`
- `parser-output-differ`
- `agent-pipeline-spawning`
- `session-qa-soul`
- `pipeline-acceptance-gates`
- `session-file-analysis`
- `skill-ab-testing`

This list is not permanent; re-evaluate worthiness each time.

## Local backup shape

Create or refresh:

```text
/Users/max/Code/library/skillmd/skills/eval/<skill-name>/
/Users/max/Code/library/skillmd/skills/eval/INDEX.md
```

The backup folder is for browsing and recovery. It is not the live SkillMD serving shape.

## Live SkillMD shape

Create or refresh flat canonical directories:

```text
/Users/max/Code/skillmd/library/skills/<skill-name>/manifest.yaml
/Users/max/Code/skillmd/library/skills/<skill-name>/SKILL.md
```

SkillMD's loader scans immediate children of `library/skills`; it does not recursively discover `library/skills/eval/<name>`.

## Z copy targets

```text
/srv/skillmd/library/skills/<skill-name>/       # live server library
/home/z9t-hub/eval/skills/<skill-name>/         # grouped backup
```

Use targeted rsync:

```bash
for name in ...; do
  rsync -az --delete "/Users/max/Code/skillmd/library/skills/${name}/" \
    "Z:/srv/skillmd/library/skills/${name}/"
done
rsync -az --delete "/Users/max/Code/library/skillmd/skills/eval/" \
  "Z:/home/z9t-hub/eval/skills/"
```

## Verification gates

Run all gates before reporting success:

```bash
ssh Z 'cd /srv/skillmd && .venv/bin/python -m skillmd_server.cli_health --quiet'
ssh Z 'sudo systemctl restart skillmd.service && sleep 1 && sudo systemctl is-active skillmd.service'
```

Then verify selected names are loaded by the server library, not merely present on disk:

```bash
ssh Z 'cd /srv/skillmd && .venv/bin/python - <<PY
from pathlib import Path
from skillmd_server.library import Library
names = ["agent-eval", "eval-project"]  # fill selected names
lib = Library(Path("/srv/skillmd/library"))
missing = [n for n in names if n not in lib.skills]
print("loaded", len(names) - len(missing), "missing", missing)
print("catalog_total", len(lib.skills), "sha", lib.catalog_sha256()[:16])
PY'
```

Also verify the grouped backup count on Z:

```bash
ssh Z 'find /home/z9t-hub/eval/skills -mindepth 1 -maxdepth 1 -type d | wc -l'
```

## Reporting note

If targeted deploy was used because broad deploy was unsafe, say so explicitly. Report the reason as a local repo/deploy hygiene issue, not as a failure of SkillMD itself.
