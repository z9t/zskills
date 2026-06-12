# Hermes profile release-smoke QA

Use this when evaluating a project that packages a Hermes profile, skill bundle, plugin, hook, persona, or sync/install script.

## Why this matters

A profile can look healthy because skills exist in the source repo while the shipped/runtime profile is broken. Common failure modes:
- Sync scripts copy multiple source trees into the same target with `--delete`, so the second copy deletes the first.
- Hook config points at a package `__init__.py` that cannot run as a standalone script.
- Installer source paths drift from the repo layout.
- Runtime profile config differs from installer templates.
- Skills reference repo-local absolute paths instead of packaged references.

## Minimum checks

Run these against both the source repo and the installed/runtime profile:

1. Skill counts
   - Count source `SKILL.md` files.
   - Count installed profile `SKILL.md` files.
   - Count exported SkillMD/library `SKILL.md` files if applicable.
   - Fail if counts unexpectedly drop or targets are empty.

2. Reference packaging
   - Count source reference files.
   - Count installed/exported reference files.
   - Scan skills for absolute user paths such as `/Users/.../repo/.../reference`.
   - Prefer packaged relative references or a documented profile reference root.

3. Sync invariants
   - Inspect `rsync --delete` calls.
   - Each logical source tree must sync to a distinct destination subtree, or to a staging directory that is atomically swapped.
   - Never sync `skills/` and `reference/` into the exact same delete-enabled destination.

4. Fresh install smoke
   - Run installer against a temporary `HERMES_HOME` where safe.
   - Assert the profile is created, skills are visible, references exist, and plugin config parses as the intended type.
   - Compare live profile config with installer-generated template for drift.

5. Hook command smoke
   - For every configured hook command, run the exact command with a representative JSON payload on stdin.
   - Assert exit code 0 and valid JSON/expected hook response.
   - Do not assume a plugin package file is executable just because it imports in-process.

6. Legal/regulated-domain golden outputs, if applicable
   - Use fixed prompts across the main skill domains.
   - Check jurisdiction, uncertainty language, primary authority, citation validity, no hallucinated cases, no irrelevant forced citations, and practical next steps.

## Output finding pattern

BLOCKER when:
- Sync can erase a distribution target.
- Runtime hook command exits nonzero.
- Fresh install cannot produce the documented profile.
- Profile skill count/export count is zero or materially wrong.

WARNING when:
- Runtime profile works only because a local repo exists at an absolute path.
- Config is accepted but uses fragile types such as JSON encoded as YAML strings.
- Golden tests do not exist for high-risk legal/safety domains.
