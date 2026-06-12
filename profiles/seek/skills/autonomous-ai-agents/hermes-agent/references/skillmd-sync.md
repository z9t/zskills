# Syncing Skills from SkillMD to Hermes

When the user runs a SkillMD library (local or server) and wants Hermes
profiles to load those skills automatically.

## Quick setup

```bash
python3 ~/Code/skillmd/scripts/sync-skillmd-to-hermes.py
```

This reads the `hermes` profile definition from the skillmd library,
copies the listed skills into `~/.hermes/skills-synced/skillmd/`, and
updates all Hermes profile configs to include that directory in
`skills.external_dirs`.

## How it works

1. **Source:** SkillMD library at `~/Code/skillmd/library/`
   - Skills: `library/skills/<name>/SKILL.md`
   - Profile definition: `library/profiles/hermes.yaml` (lists which skills)
2. **Target:** `~/.hermes/skills-synced/skillmd/<name>/SKILL.md`
3. **Config update:** Adds `skills.external_dirs: [<target>]` to every
   profile's `config.yaml`

## Skill types handled

- **Standard skills:** `SKILL.md` copied directly
- **Jinja2 templates:** `SKILL.md.j2` copied as `SKILL.md` (localiser, localiser-light)
- **Governance skills:** `script-first`, `modular-first`, `skill-review-cycle` are
  skipped — they live in AGENTS.md, not as standalone skills
- **Support files:** `scripts/`, `templates/`, `references/`, `assets/` subdirs
  are copied alongside the SKILL.md

## Pitfalls

- **HERMES_HOME:** When running from a profile session, `HERMES_HOME` points to
  the profile dir, not the base `~/.hermes/`. The script must use the absolute
  base path, not the env var.
- **SkillMD format differs from Hermes:** SkillMD uses flat `skills/<name>/SKILL.md`;
  Hermes expects `skills/<category>/<name>/SKILL.md`. The script groups everything
  under a single `skillmd` category.
- **Auth not needed for local sync:** If the library is local, no MCP token needed.
  For server sync (from z9t-hub), the skillmd server at `100.123.250.84:8765/mcp`
  requires bearer auth (SKILLMD_TOKEN) — but rsync over SSH is simpler if SSH to
  z9t-hub is authorized.
- **Re-run on skillmd updates:** The sync is one-shot. Set up a cron job or re-run
  manually when the skillmd library changes.
