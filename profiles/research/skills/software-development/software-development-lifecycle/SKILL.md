---
name: software-development-lifecycle
description: "Use when planning, spiking, debugging, testing, reviewing, simplifying, or verifying code changes. Combines class-level development process guidance with debugger-specific recipes."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, tdd, debugging, code-review, verification, cleanup]
    related_skills: [plan]
---

# Software Development Lifecycle

## Overview

This umbrella covers the reusable coding-process classes that should guide most implementation work: disposable spikes, root-cause debugging, test-driven development, debugger use, pre-commit verification, independent code review, and simplification passes.

## When to Use

- User asks to implement, debug, refactor, verify, review, or ship code.
- A failure needs root-cause analysis before fixes.
- A new behavior should be protected by tests.
- Recent changes need cleanup or independent review.
- A Python or Node process needs real breakpoints instead of log guessing.

## Default Flow

1. **Orient:** inspect repo, status, task, and relevant files.
2. **Choose mode:** spike, TDD, debugging, or cleanup.
3. **Change in small steps:** keep a tight edit/test loop.
4. **Verify:** run real commands; never invent test output.
5. **Review:** use independent review for non-trivial changes.
6. **Summarize:** report files changed, commands run, and remaining risk.

## Spikes

Use spikes to answer uncertainty before committing to production code.

- Make the experiment disposable.
- Define the question and success criteria up front.
- Prefer minimal prototypes over architecture debates.
- End with a verdict: pursue, abandon, or revise.

Do not polish spike code unless the user chooses to convert it into production work.

## Systematic Debugging

Iron law: **no fixes without root cause investigation first**.

1. Reproduce the failure.
2. Read the exact error/trace/log.
3. Identify recent changes and execution path.
4. Form hypotheses and test them one at a time.
5. Fix the smallest root cause.
6. Add regression coverage.

## Test-Driven Development

For behavior changes, prefer RED-GREEN-REFACTOR:

1. Write the failing test first.
2. Run it and confirm it fails for the expected reason.
3. Implement the minimal passing change.
4. Run the targeted test, then broader suite.
5. Refactor while tests stay green.

Exceptions: throwaway prototypes, generated code, and pure configuration changes.

## Debuggers

Use real debuggers when logs are insufficient.

### Python

```bash
python -m pdb script.py
pytest -k failing_test --pdb
python -m debugpy --listen 5678 --wait-for-client app.py
```

### Node.js

```bash
node inspect script.js
node --inspect-brk app.js
```

For Hermes UI/TUI debugging, use the inspector/CDP route rather than adding broad console noise.

## Pre-Commit Verification and Review

Before declaring work done:

```bash
git diff --stat
git diff --check
# run project-specific tests/lints/builds
```

For non-trivial edits, ask an independent reviewer/subagent to inspect the diff for correctness, security, tests, and maintainability. Verify any finding before applying or reporting it.

## Simplification Passes

Use after a feature works but feels messy. Run focused reviewers for reuse, quality, and efficiency; aggregate only findings that improve the code without changing behavior.

## Common Pitfalls

1. **Debugging by random edits.** Reproduce and isolate first.
2. **Skipping RED verification.** A test that never failed may test nothing.
3. **Stopping at implementation.** Run tests and inspect the diff.
4. **Overusing external reviewers for tiny edits.** Keep simple tasks simple.
5. **Leaving spike code in production paths.** Either discard or intentionally graduate it.

## Verification Checklist

- [ ] Correct development mode selected.
- [ ] Root cause or acceptance criteria stated.
- [ ] Tests/lints/builds run with real output.
- [ ] Diff reviewed for accidental changes.
- [ ] Any remaining risk/blocker disclosed.
