---
name: skillmd-library-operations
description: Use when updating, porting, validating, or deploying SkillMD library skills to the md server. Covers manifest generation, profile-skill sync, health gates, deployment, and remote verification.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [skillmd, skills, md-server, deployment, library, mcp]
    related_skills: [hermes-agent-skill-authoring]
---

# SkillMD Library Operations

## Overview

Use this skill when the user asks to push skills to the md server, sync skills from a Hermes profile into SkillMD, update the SkillMD catalogue, or verify that SkillMD is serving a skill. SkillMD is a separate markdown/MCP skill library, not the same thing as the active Hermes profile's `~/.hermes/profiles/<profile>/skills/` tree.

The target shape is class-level skills with rich `SKILL.md` files and optional `references/`, `templates/`, and `scripts/` support files. Avoid turning every session into a narrow one-off skill. If the source is narrow but useful, fold it into an existing umbrella or add a support file under that umbrella.

## When to Use

Use when:

- The user says “push the skills to the md server”, “sync these skills to SkillMD”, or provides paths under `~/.hermes/profiles/<profile>/skills/` for publication.
- A SkillMD skill exists locally but does not show up in the server catalogue.
- You need to update `/Users/max/Code/skillmd/library/skills/` and deploy it to z9t-hub.
- You need to preserve supporting files such as `references/`, `templates/`, or `scripts/` along with `SKILL.md`.

Do not use for:

- Editing Hermes bundled skills in-place.
- Publishing secrets, credentials, or private transient logs.
- Creating one-session-one-skill artifacts when an umbrella skill or reference file would fit.

## Key Locations

Local SkillMD repo:

```text
/Users/max/Code/skillmd
```

Local SkillMD library:

```text
/Users/max/Code/skillmd/library/skills/<skill-name>/
```

Remote md server library on z9t-hub:

```text
/srv/skillmd/library/skills/<skill-name>/
```

Deployment script:

```text
/Users/max/Code/skillmd/scripts/deploy.sh
```

## Important Contract: `manifest.yaml` Is Required

SkillMD loads skills from directories that contain `manifest.yaml`. A copied `SKILL.md` alone may sit on disk but not appear in `list_skills`, health output, or the MCP catalogue.

A minimal manifest looks like:

```yaml
name: example-skill
description: Use when doing the class of work this skill covers.
tags:
  - shared
vars: {}
files:
  - source: SKILL.md
    dest: SKILL.md
    mode: 420
    raw: true
```

Include support files explicitly:

```yaml
files:
  - source: SKILL.md
    dest: SKILL.md
    mode: 420
    raw: true
  - source: references/topic.md
    dest: references/topic.md
    mode: 420
    raw: true
  - source: scripts/helper.mjs
    dest: scripts/helper.mjs
    mode: 493
    raw: true
```

## Profile-to-SkillMD Sync Workflow

1. Inspect the user-provided source paths.
   - Direct skill dirs contain `SKILL.md`.
   - Category dirs may contain many nested `*/SKILL.md` files.
   - Descriptor-only dirs, such as a `DESCRIPTION.md` with no `SKILL.md`, are not loadable skills unless converted into a real skill.
2. For each source skill, read the frontmatter `name` and use that as the SkillMD directory name unless there is an intentional compatibility reason not to.
3. Compare with existing SkillMD entries before overwriting.
   - Preserve a newer or richer SkillMD copy if the source profile copy is older or narrower.
   - Example: keep an enhanced full-page screenshot SkillMD entry with a-eyes/manual browser integration rather than overwriting it with an older profile-local copy.
4. Copy the entire skill directory, excluding `.DS_Store`, `__pycache__`, and bytecode.
5. Write or update `manifest.yaml` for every loadable skill.
6. Run the health gate.
7. Deploy with restart.
8. Verify remote files and service state.

## Validation and Deploy Commands

From `/Users/max/Code/skillmd`:

```sh
bin/skillmd-health --quiet
bin/skillmd-bp --quiet --write-queue
bash scripts/deploy.sh --restart
```

Expected deploy behavior:

- Health check blocks deploy only on critical issues.
- Best-practice check is advisory; it may report a review queue without blocking.
- Deploy rsyncs `server`, `library`, `pyproject.toml`, and vendored Pidge when present.
- Restart confirms `skillmd.service` is active.

Remote verification pattern:

```sh
ssh Z 'set -euo pipefail
cd /srv/skillmd
for name in skill-a skill-b; do
  test -f "library/skills/$name/manifest.yaml"
  test -f "library/skills/$name/SKILL.md"
done
./bin/skillmd-health --quiet
systemctl is-active skillmd.service
'
```

## Common Pitfalls

1. **Copying `SKILL.md` without `manifest.yaml`.** The file exists but SkillMD does not load it. Always generate/update the manifest.

2. **Overwriting a richer SkillMD entry with an older profile copy.** Compare size, modification time, and content intent. Preserve the richer class-level version when it has newer integration details.

3. **Treating category folders as skills.** A category path may contain many nested `SKILL.md` files. Traverse it; do not publish the category folder itself unless it has a real `SKILL.md` and manifest.

4. **Ignoring descriptor-only folders.** A folder with only `DESCRIPTION.md` is useful context but not loadable by SkillMD as a skill. Mirror it only if the user explicitly wants the file preserved, or convert it into an umbrella skill.

5. **Letting advisory best-practice rejects stop urgent deploys.** `skillmd-bp` review queues are important, but the deploy script treats them as advisory. Report them clearly without blocking when health is clean.

6. **Creating narrow one-session SkillMD skills.** Prefer updating umbrella skills or adding `references/<topic>.md` support files.

## Verification Checklist

- [ ] Every intended skill directory has `SKILL.md` and `manifest.yaml`.
- [ ] `manifest.yaml` includes all support files that should be served.
- [ ] `bin/skillmd-health --quiet` reports zero critical issues.
- [ ] `scripts/deploy.sh --restart` completes successfully.
- [ ] Remote `/srv/skillmd` has the expected files.
- [ ] Remote `./bin/skillmd-health --quiet` passes.
- [ ] `skillmd.service` is active.

## References

- `references/profile-skill-sync-2026-05.md` records a concrete seek-profile-to-SkillMD sync pattern, including manifest generation and preserving a newer full-page screenshot skill.