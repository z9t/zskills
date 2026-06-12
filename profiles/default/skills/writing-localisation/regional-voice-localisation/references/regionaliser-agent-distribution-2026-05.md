# Regionaliser agent distribution pattern (2026-05)

Use when a regional/localisation toolkit needs to be available to multiple agent runtimes, not just as a CLI.

## Canonical shape

Keep one canonical project repo with these surfaces:

- `skills/localiser/SKILL.md` — full class-level skill for rich regionalisation work: data design, source notes, CLI/API/plugin/MCP usage, verification, and publishing.
- `skills/localiser-light/SKILL.md` — compact default skill for quick rewrites, spelling/vocabulary checks, region detection, and short caveats.
- `core/regionaliser/tool_api.py` — shared JSON-friendly handlers.
- `core/regionaliser/tool_schemas.py` — shared JSON schemas.
- `plugins/hermes-localiser/` — thin Hermes plugin wrapper.
- `core/regionaliser/mcp_server.py` plus a repo-local script — lightweight stdio MCP wrapper for Claude Code/Codex/Hermes.
- installer scripts that copy skills/plugins into runtime-specific locations.

Avoid keeping generated regional skills scattered in legal/project folders. Prefer one canonical repo and generated outputs under that repo; project folders should reference or install from the canonical source.

## Install matrix used

- Install `localiser-light` broadly: default Hermes profile, all Hermes profiles, Claude, Codex.
- Install full `localiser` only where deeper context is worth the extra instruction load: e.g. seek, soop, knowall, research, qa-eval, denuto.
- When publishing to SkillMD, add both skills to `library/skills/`; add `localiser-light` to Claude/Codex profile manifests; add both light and full to Hermes or specialist profiles as appropriate.

## Cleanup rule

When consolidating older localised skills:

1. Search legal/project/profile trees for old generated `au-english`, `us-english`, `uk-english`, `ca-english` skill copies.
2. Remove only the duplicate generated skill directories, not the source data or project docs.
3. Verify no old copies remain before reporting.
4. Keep canonical skills in the Regionaliser repo and SkillMD library.

## Verification sequence

Run the project checks first:

```bash
python3 -m py_compile core/regionaliser/*.py core/scripts/*.py
python3 core/scripts/validate.py
python3 core/scripts/build_db.py --regions au,us,uk,ca
python3 core/scripts/build_skills.py --regions au,us,uk,ca
python3 -m unittest discover -s tests -q
```

Then verify distribution:

```bash
python3 core/scripts/install_agent_skills.py
# verify expected profile skill files exist
# deploy/sync SkillMD, then verify server has library/skills/localiser and localiser-light
```

## Pitfalls

- Do not let every generated regional pack become its own long-lived skill in legal/project folders. That creates stale duplicates and confuses future agents about the canonical source.
- Do not install the full skill everywhere by default; use `localiser-light` for broad default behaviour and reserve full `localiser` for profiles doing deep research/review/context work.
- Do not store absolute personal paths in SkillMD templates; template them where possible or keep path-specific installers in the project repo.
