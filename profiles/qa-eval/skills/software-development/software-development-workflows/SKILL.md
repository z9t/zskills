---
name: software-development-workflows
description: "Software development workflow umbrella: planning, spikes, TDD, systematic debugging, debug tooling, code inspection, and pre-commit review."
version: 1.0.0
metadata:
  hermes:
    tags: [software-development, planning, debugging, testing, code-review, inspection]
---

# Software Development Workflows

Use this umbrella for class-level software work that is not tied to a specific external platform: implementation planning, experimental spikes, test-driven development, systematic debugging, local debug tooling, codebase inspection, and pre-commit review.

## Planning

When the user asks for a plan, write concrete bite-sized steps tied to files, commands, tests, risks, and verification. In plan-only mode, do not execute implementation; save the plan if requested.

## Spikes

Use a spike for uncertain technical decisions. Keep it disposable, time-boxed, and evidence-producing. The output is a recommendation backed by a small experiment, not production code unless explicitly promoted.

## TDD

Use RED-GREEN-REFACTOR for new behavior or bug fixes when feasible:

1. Write or identify a failing test first.
2. Run it and capture the failure.
3. Implement the smallest fix.
4. Re-run the target test and relevant suite.
5. Refactor only after green.

## Systematic debugging

Do not guess-fix. Reproduce, observe, form hypotheses, isolate root cause, patch the minimal cause, and verify. Preserve evidence: error output, reproduction command, changed files, and passing verification.

## Debug tooling

- Python: use pytest, pdb, or debugpy depending on interactivity and reproducibility.
- Node: use `--inspect`/Chrome DevTools Protocol for runtime inspection when logs are insufficient.
- Hermes TUI/slash command issues: inspect Python gateway/backend plus Ink UI layers; reproduce in the actual command path.

## Codebase inspection

For repository inventory, use language/file counts, dependency manifests, architecture notes, and key entry points. Prefer deterministic tools and summarize structure before recommending changes.

## Pre-commit / pre-push review

Before committing or opening a PR, inspect `git status`, diffs, staged changes, secrets, conflict markers, lint/test results, and risky behavior changes. Report findings by severity and fix blockers when asked.

## Verification rule

When asked to build/run/verify, finish with actual tool output: command, result, and any remaining blocker. Do not stop at a plan when execution was requested.
