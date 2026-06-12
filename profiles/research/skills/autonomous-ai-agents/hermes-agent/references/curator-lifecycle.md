# Curator lifecycle reference

Hermes Curator is the background lifecycle system for agent-created skills. It is profile-scoped: in a named profile it operates under `~/.hermes/profiles/<profile>/skills/`; in default it operates under `~/.hermes/skills/`.

Primary sources:
- Docs: `/Users/max/.hermes/hermes-agent/website/docs/user-guide/features/curator.md`
- Implementation: `/Users/max/.hermes/hermes-agent/agent/curator.py`
- CLI: `/Users/max/.hermes/hermes-agent/hermes_cli/curator.py`
- Origin/design issue: https://github.com/NousResearch/hermes-agent/issues/7816
- Local seek run evaluated 2026-05-26: `/Users/max/.hermes/profiles/seek/logs/curator/20260525-163733/`

## What it does

- Tracks skill lifecycle metadata in sidecars (`.usage.json`, `.curator_state`) rather than mutating `SKILL.md` on every use.
- Classifies agent-created skills as `active`, `stale`, or `archived`.
- Uses deterministic time-based transitions plus an auxiliary-model LLM review pass.
- Archives rather than hard-deletes; recovery is via `hermes curator restore <skill>` or rollback snapshots.
- Supports `pin`/`unpin` so rare-but-important skills are protected.
- Defers the first scheduled run after install/update by one full interval; use `hermes curator run --dry-run` to preview immediately.

## Operational commands

```bash
hermes curator status
hermes curator run --dry-run
hermes curator run
hermes curator backup
hermes curator rollback --list
hermes curator rollback --id <ts>
hermes curator pin <skill>
hermes curator restore <skill>
hermes curator list-archived
```

For another profile, set `HERMES_HOME` or run from that profile context:

```bash
HERMES_HOME=/Users/max/.hermes/profiles/seek hermes curator status
```

## Known gaps and hazards

- Curator source-of-truth can diverge if the LLM review uses raw `terminal` moves/patches instead of only `skill_manage`. In the seek-profile run on 2026-05-25, the filesystem showed 25 archived directories, while `run.json` recorded only 16 archived / 15 consolidated / 1 pruned. Treat report counts as advisory; verify the filesystem and `run.json` together.
- `.usage.json` may not reflect archived/absorbed metadata after manual/terminal moves. Check archive directories directly.
- Cross-references are not always rewritten. After a large consolidation, search active skills for archived names and patch stale links.
- The design issue still calls out unimplemented negative/environment-dependent claim revalidation and stale-skill prompt filtering.

## Recommended local process

1. Always run `hermes curator run --dry-run` before a large profile cleanup.
2. Save/confirm a backup ID before mutation.
3. For >5 proposed archives, require a human-readable diff: archived name → umbrella, exact section/reference file that preserves content, and active cross-reference rewrite plan.
4. Prefer `skill_manage(action="delete", absorbed_into="umbrella")` over raw `mv` so metadata, reports, and downstream references stay consistent.
5. After mutation, verify:
   - archive count on disk,
   - `run.json` counts,
   - `hermes curator status`,
   - no active `SKILL.md` references archived names except intentional historical notes,
   - cron skill references were rewritten.

## Research basis

Current skill research supports curation rather than unbounded accumulation:
- SkillsBench (arXiv:2602.12670): curated skills improved average pass rate by 16.2 pp; self-generated skills had no average benefit.
- SkillRet (arXiv:2605.05726): realistic large skill libraries make skill retrieval a systems challenge.
- More Skills, Worse Agents? (arXiv:2605.24050): expanding a library can degrade performance via skill shadowing/context overhead.
- Skill Drift Is Contract Violation (arXiv:2605.10990): skills decay as APIs/services/configuration evolve; maintenance should validate role-bearing assumptions.
