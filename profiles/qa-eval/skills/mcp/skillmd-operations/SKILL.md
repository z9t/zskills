---
name: skillmd-operations
description: >
  Operate the local SkillMD skill library and server: port skills into the
  canonical library, create grouped backups, push selected skills to z9t-hub,
  run health checks, restart the SkillMD service, and avoid unsafe broad deploys
  when the repo has unrelated dirty state. Use when the user asks to push,
  update, or sync skills to SkillMD, create SkillMD backups, deploy SkillMD to Z,
  or debug SkillMD library health/deploy issues.
---

# SkillMD Operations

Use this when working on Max's SkillMD library or server.

## Canonical model

- Local repo: `/Users/max/Code/skillmd/`.
- Local canonical live library: `/Users/max/Code/skillmd/library/skills/<skill-name>/`.
- Z server root: `/srv/skillmd/`.
- Z canonical live library: `/srv/skillmd/library/skills/<skill-name>/`.
- Z grouped eval backup convention: `/home/z9t-hub/eval/skills/`.
- Local grouped eval backup convention: `/Users/max/Code/library/skillmd/skills/eval/`.

Important: the SkillMD server only loads skills from first-level directories under `library/skills/<name>/manifest.yaml`. Grouped folders such as `skills/eval/<name>/` are backup/catalog bundles unless the server loader is changed. Do not rely on nested grouped folders for live serving.

## Safe workflow for pushing selected skills

1. Discover whether the SkillMD repo is clean before broad deploys:
   - `git -C /Users/max/Code/skillmd status --short`
2. If the repo has unrelated dirty state or full health is blocked by unrelated manifests, do not run a broad `scripts/deploy.sh --restart` unless the user explicitly wants all dirty state pushed.
3. For selected skill updates, copy/port each skill into flat canonical SkillMD dirs:
   - `/Users/max/Code/skillmd/library/skills/<name>/`
   - ensure every copied skill has a valid `manifest.yaml` whose `name` equals the directory name.
4. Create any requested grouped backup separately, for operator browsing only.
5. Validate selected manifests locally if full library health is blocked by unrelated state.
6. Targeted-push selected canonical directories to Z:
   - `rsync -az --delete /Users/max/Code/skillmd/library/skills/<name>/ Z:/srv/skillmd/library/skills/<name>/`
7. Push grouped backup if requested:
   - `rsync -az --delete /Users/max/Code/library/skillmd/skills/eval/ Z:/home/z9t-hub/eval/skills/`
8. Run remote health on Z before restart:
   - `ssh Z 'cd /srv/skillmd && .venv/bin/python -m skillmd_server.cli_health --quiet'`
9. Restart and verify the service:
   - `ssh Z 'sudo systemctl restart skillmd.service && sleep 1 && sudo systemctl is-active skillmd.service'`
10. Verify the library loads the target skills, not just that files copied:
   - run a small remote Python probe using `skillmd_server.library.Library('/srv/skillmd/library')` and check selected names are present.

## Manifest requirements

For copied raw skills, use `manifest.yaml` with at least:

```yaml
name: skill-name
description: "..."
tags: [eval, qa]
profile: claude
vars: {}
files:
  - source: SKILL.md
    dest: SKILL.md
    mode: 0o0644
    raw: true
```

Add every support file (`references/`, `scripts/`, `templates/`, `agents/`, etc.) to `files`. Preserve executable modes for scripts.

## Pitfalls

- Do not nest live SkillMD skills under category folders unless you also update the server loader; current loader scans only immediate children of `library/skills`.
- Do not mistake a successful file copy for a successful SkillMD deployment. Always run remote health and a library-load probe.
- Do not use broad deploy as a workaround for selected skill pushes when unrelated dirty state exists.
- Avoid writing session-specific one-off skills. Prefer class-level umbrella skills plus `references/` for session detail.

## References

- `references/targeted-eval-skill-deploy.md` — concrete session pattern for pushing eval/QA skills with local and Z backup folders while avoiding unrelated dirty repo state.
