---
name: eval-project
description: Review one or more local software projects and propose evidence-backed QA, tests, ongoing checks, and milestones. Use when asked to evaluate project health, current state, test coverage, release readiness, regression risk, QA plans, smoke tests, acceptance gates, or multi-project portfolios.
---

# Eval Project

Use this skill to inspect local projects harshly and produce actionable QA/test plans. Assume every project has defects until proven otherwise.

## Core workflow

1. Load relevant companion skills before inspection:
   - `codebase-inspection` for repo inventory and language/test discovery.
   - `requesting-code-review` when reviewing diffs or release readiness.
   - `test-driven-development` when proposing new implementation tests.
   - Domain-specific skills when obvious: web/browser, GitHub, Swift/macOS, CLI/TUI, security, etc.
2. Run a read-only inventory first. Prefer the bundled script:
   ```sh
   python3 scripts/project-qa-inventory.py PROJECT_DIR [PROJECT_DIR ...]
   ```
   If running from the skill directory is inconvenient, use the copy in the shared script library if present:
   ```sh
   python3 ~/Code/skillmd/library/scripts/project-qa-inventory/project-qa-inventory.py PROJECT_DIR [PROJECT_DIR ...]
   ```
   If system `python3` is old and fails before emitting JSON, retry with `python3.11`. The bundled script tolerates missing `tomllib` by reporting `pyproject_error`, but older external copies may not.
3. When the evaluation itself adds or touches SkillMD script-library entries, validate the manifest schema before drawing conclusions about SkillMD health. Current manifests require `language` and `file`, not legacy `entrypoint`/`usage` fields. See `references/skillmd-script-manifest-loader.md` for the repro pattern and known-good shape.
4. When evaluating a project that packages a Hermes profile, skill bundle, plugin, hook, persona, or sync/install script, run a release-smoke gate before trusting the repo state. Check source vs installed skill counts, reference packaging, sync `--delete` targets, fresh-install behavior, exact hook commands, and config type drift. See `references/hermes-profile-release-smoke.md`.
5. Identify project boundaries before trusting git data:
   - Check whether each folder has its own `.git`.
   - Record `git rev-parse --show-toplevel`.
   - Treat home-directory toplevels as noisy and unreliable for project health.
5. Read docs and manifests before running tests:
   - README, DEVELOPMENT, START-HERE, ROADMAP, HANDOFF.
   - package.json, pyproject.toml, Package.swift, Makefile/justfile, CI workflows.
   - Existing test files and smoke scripts.
6. Run existing safe checks where practical:
   - Python: `python3 -m pytest -q`, or project-documented command.
   - Node: `npm test`, `npm run validate`, `npm run check`.
   - Swift: `swift test`.
   - CLI smoke scripts in temp roots only.
   Avoid commands that mutate live config, call paid APIs, write production paths, kill processes, or alter system files unless explicitly approved.
7. Use subagents for portfolios or large projects:
   - Split by 2-3 projects per subagent.
   - Ask for current state, command results, highest-risk gaps, concrete tests, milestones.
   - Verify any surprising subagent claim with direct tools before finalizing.
8. Synthesize findings with severity:
   - BLOCKER: current tests/checks fail, release cannot be trusted, dangerous side effect risk, security/privacy bypass, no reproducible test entrypoint.
   - WARNING: insufficient coverage, untested integration, dirty repo, lint/type gaps, fragile fixtures, missing schema/golden tests.
   - NOTE: quality improvements, nice-to-have checks, documentation cleanup.
9. If staged `eval/` and `plans/` folders already exist and work is in flight, do a mid-flight plan audit instead of restarting from scratch:
   - Verify every project has `eval/qa-eval-section.md`, `eval/verification.md`, `eval/next-phase-prompt.md`, `plans/README.md`, and all intended stage folders.
   - Check that Stage 00 names a canonical local check command, repo/dirty-state policy, side-effect policy, and clean-shell evidence format.
   - Add `eval/midflight-qa-addendum.md` when a safe patch is needed. Use the shared script if available:
     ```sh
     python3 ~/Code/skillmd/library/scripts/portfolio-qa-midflight-addendum/portfolio-qa-midflight-addendum.py SPEC.json
     ```
   - Do not silently overwrite SOOP/operator plans; add additive patches unless explicitly asked to rewrite.

## What to inspect

For each project, collect:
- Repo boundary and dirty state.
- Language/runtime/package manager.
- Existing tests and documented commands.
- Test results you actually ran.
- User-facing product surfaces: CLI commands, servers, extensions, apps, APIs, generated artifacts.
- Safety surfaces: filesystem writes, network calls, provider credentials, subprocesses, auth, destructive/system actions.
- Artifact contracts: JSON schemas, generated outputs, golden fixtures, compatibility promises.
- Integration boundaries with sibling projects.

## Test plan patterns

Prefer concrete tests over general advice.

CLI tools:
- `--help`, invalid args, missing files, malformed JSON, unwritable output dir.
- Machine-readable JSON mode parsed with `python3 -m json.tool` or equivalent.
- Temp-root isolation for all filesystem writes.
- Path traversal, symlink/hardlink poisoning, control-character output, secret redaction.

Web/browser tools:
- Hermetic local fixture server.
- Static vs dynamic pages, timeouts, redirects, large pages, console errors.
- Browser automation smoke plus artifact/schema validation.

Generated-artifact systems:
- JSON Schema or strict shape tests.
- Determinism with fixed seed/run-id.
- No absolute user paths, secrets, source provenance, or provider keys in public artifacts.
- Golden fixture replay for backward compatibility.

AI/capability benchmark systems:
- Do not label safety/schema/crash/integration checks as an AI benchmark unless frozen inputs, golden labels, and baselines exist.
- Live-domain or live-system sweeps are useful robustness smoke tests, but they are not reproducible accuracy benchmarks because the target can mutate.
- Without golden labels, do not claim accuracy, precision, recall, F1, false-positive rate, or false-negative rate; manual spot checks are calibration only unless statistically designed.
- Require at least one trivial/static baseline and one plausible strong baseline before interpreting raw scores.
- For labeled evals, require annotation protocol, inter-rater reliability target, adjudication flow, leakage/surprise split, and longitudinal run ledger.
- For pipeline/product evals, prefer full product-path tests over component-only checks; score stages separately so failures are attributable.
- Before freezing live corpora, estimate storage, choose capped capture tiers, and use a pilot to measure actual p50/p95 size and cap-hit rate.
- See `references/ai-benchmark-vs-qa-harness.md` for the milestone ladder and terminology guardrails.
- See `references/ai-benchmark-storage-fullstack.md` for full-stack pipeline benchmarking, corpus tiering, label-confidence levels, and storage/capture budgets.

Network/provider clients:
- Mock server contract tests for 200/401/403/404/429/5xx/malformed JSON/timeouts.
- Credential redaction in logs/errors/UI.
- Live smoke only behind explicit secret/budget gate.

Mac/system apps:
- Unit tests are not enough for privileged helpers, launch daemons, menu bar UI, AppleScript, system config writes, process killing.
- Require dry-run, backup, rollback, VM/sandbox integration smoke, and manual release checklist.

Multi-package monorepos:
- One canonical `scripts/test-all` or equivalent.
- Collection/import must pass from repo root.
- Test harness must block live side effects by default.
- Runtime artifacts must be ignored/quarantined.

## Output format

Keep terminal output direct. Use this structure:

```text
QA review complete.

Immediate blockers:
BLOCKER: <finding>
Why it matters: <impact>
Repro: <command/path>
Suggested fix: <fix>

Current test results:
<project>: <command> -> PASS/FAIL + key detail

Per-project QA plan:
1. <project>
Current place: <brief evidence-backed state>
Add tests:
- <specific test>
Milestones:
- M0: <first gate>
- M1: <next gate>

Cross-project ongoing QA:
- <portfolio gate>
```

Do not claim tests pass unless you ran them or the user provided results. Label static-only conclusions as static-only.

## Red flags to call out hard

- A smoke test fails even if unit tests pass.
- Test collection/import fails.
- `swift test` or equivalent reports passing assertions but exits nonzero.
- File descriptor/thread/resource exhaustion hides failures.
- Tests write to live user config or production paths.
- Repo contains runtime DB/WAL/cache/build artifacts.
- Generated artifacts contain absolute user paths or source/private provenance.
- Existing tests only check string presence instead of behavior/schema.
- Important test files exist but are not wired into package scripts/CI.
