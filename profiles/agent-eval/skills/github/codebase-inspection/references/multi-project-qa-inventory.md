# Multi-project QA inventory and test-plan workflow

Use this when asked to review several local projects and propose tests, QA gates, ongoing checks, or milestones.

## Durable pattern

1. Inventory before judging.
   - For each path, capture whether it exists, whether it is a standalone git repo, git top-level, dirty-count, last commit, file count, language/file-extension mix, test files, CI/config files, package/pyproject scripts, and README/ROADMAP QA hints.
   - Do not trust `git status` if the project resolves to a parent/home directory repo; call this out as a release/change-review risk.

2. Run safe existing checks where practical.
   - Prefer commands already declared in package metadata or docs: `npm test`, `npm run validate`, `python -m pytest`, `swift test`, smoke scripts.
   - For Python repositories, use cache/bytecode suppression when you need read-only inspection: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider`.
   - Distinguish assertion-level pass from process-level pass. Example: Swift Testing may report all tests passed while `swift test` exits nonzero because xctest crashed; that remains a blocker.

3. Separate current state from proposed QA.
   - Current state: evidence from files/commands.
   - Highest-risk gaps: why the existing checks are insufficient.
   - Concrete test cases: specific fixtures, commands, negative cases, and adversarial cases.
   - Ongoing checks/milestones: ordered gates from M0 onward.

4. Be harsh about release blockers.
   - Failing smoke tests, root pytest collection failures, nonzero test exits, resource leaks, dirty/generated runtime artifacts, and tests not wired into package scripts are blockers/warnings, not cosmetic notes.

## Common findings to look for

- Projects that are not standalone repos and resolve `git rev-parse --show-toplevel` to a parent/home directory.
- Tests that pass narrowly but do not prove the product’s main promise.
- Smoke scripts doing real security coverage while unit tests pass; a failing smoke is release-blocking.
- Full-suite failures hidden by resource exhaustion such as file descriptor leaks.
- Test files present but not wired into `npm test`/`validate`.
- Generated runtime state committed or left inside the release surface (`.sqlite-wal`, `.sqlite-shm`, `.DS_Store`, cache/build output).
- Tools that write live user config without temp-root tests, dry-run, backup, atomic write, and rollback coverage.
- Source-safety products needing adversarial leak corpora, not only happy-path fixtures.

## Useful inventory fields

For each project, collect:

- `path`, `exists`, `has_own_git`, `git_toplevel`, `git_dirty_count`, `last_commit`
- `file_count`, top extensions/languages
- test files and test count
- config files: `package.json`, `pyproject.toml`, `Makefile`, `pytest.ini`, `tsconfig.json`, CI workflows
- package scripts / pyproject console scripts
- README/DEVELOPMENT/ROADMAP lines containing `test`, `smoke`, `validate`, `check`, `doctor`, `milestone`, `roadmap`

## Reporting shape

Use a compact per-project structure:

```text
<Project>
Current place:
- evidence-backed bullets

Existing checks observed:
- command -> result

Findings:
- BLOCKER/WARNING/NOTE items if relevant

Add tests:
- concrete test cases

Milestones:
- M0: immediate blocker
- M1: first reliable gate
- M2+: integration/release gates
```

End with cross-project priorities sorted by risk, not by project order.
