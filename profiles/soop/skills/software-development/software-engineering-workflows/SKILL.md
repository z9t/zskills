---
name: software-engineering-workflows
description: "Class-level software engineering workflows: inspection, planning, spikes, TDD, debugging, code review, QA, and debugger tooling."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [software-development, debugging, tdd, planning, code-review, qa, inspection]
---

# Software Engineering Workflows

Use this umbrella for general software-development process skills: codebase inspection, implementation planning, spikes, TDD, systematic debugging, pre-commit review, exploratory QA/dogfooding, Python debugpy, Node inspector, and infrastructure/site audits.

## Start by choosing the mode

- **Inspection**: map languages, LOC, entrypoints, dependencies, and risky hotspots.
- **Plan**: write bite-sized tasks with file paths, tests, and acceptance gates.
- **Spike**: build throwaway proof to validate uncertain approaches before committing.
- **TDD**: reproduce with a failing test first, then implement, then refactor.
- **Debugging**: understand and isolate root cause before patching.
- **Review/QA**: inspect diffs or app behavior and report actionable findings.

## Planning

Plans should be executable: objective, constraints, file/task list, validation commands, rollback notes, and done criteria. Store plans in the requested location when the user asks for plan mode.

## TDD and debugging

For bugs, prefer RED-GREEN-REFACTOR: write or identify a failing test/repro, make minimal code change, rerun targeted tests, then broaden validation. For hard bugs, use a four-phase loop: observe, hypothesize, isolate, fix/verify.

## Code review and requesting review

Check security, correctness, maintainability, tests, docs, and performance. For pre-commit review, run configured quality gates and auto-fix low-risk issues where appropriate.

## Debugger tooling

- Python/debugpy: attach or launch with a DAP-compatible client; use breakpoints/watch expressions to inspect runtime state.
- Node inspector: run with `--inspect`, connect via Chrome DevTools Protocol, and inspect stack/variables.

## QA and infrastructure audits

Dogfood web apps by reproducing user flows, collecting screenshots/logs, and filing clear evidence. For site infrastructure, check availability, TLS, redirects, headers, edge/cache behavior, DNS, and performance basics.

## Verification discipline

A task is not done until the relevant tests/checks/tools have actually run and their real output has been reported.
