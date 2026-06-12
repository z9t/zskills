# Node.js ESM TDD — Session Transcript Notes
# a-eyes_mk2 builder handoff consolidation (item 4 of improvement plan)
# Date: 2026-05-09

## What happened

RED phase: 13 tests written for builder-handoff artifact contract across 4 scripts.
GREEN phase: 3 scripts patched (build-harness.mjs already had workspace helper; we verified remaining structure was sound), all 28 tests pass.

## Pattern confirmed

**ESM modules can't be imported by Python's importlib.util** — Node ESM and Python are incompatible type systems.
The correct two-layer approach (already in skill) is:
1. `node --check` for syntax
2. `node --input-type=module --eval "import ..."` via subprocess for runtime behavior

This session confirmed the pattern at scale across 4 scripts and 28 tests.

## Patching order matters

When the RED test catches hardcoded paths across 8 files, don't patch all at once.
Sequential patching with test re-runs between each gives earlier signal on whether your fix worked.
This session did: patch 1 → test → verify red/green → patch 2 → test → ...

## The `*/` comment bug was already in the skill — but the trigger was new

The skill mentions `*/` inside comments prematurely closing block comments.
The specific case this session: `a-eyes-workstreams/*/` in a comment body inside `a-eyes-workspace-helper.mjs`.
Fix: rewrote to `a-eyes-workstreams/(star-glob)/` or just `a-eyes/ and a-eyes-workstreams/`.
This exact glob form is now documented as a known trigger.

## JSON serialization gotcha

Python `json.dumps([1,2,3,4])` produces `[1,2,3,4]` (no spaces).
Python `json.dumps([1, 2, 3, 4])` produces `[1, 2, 3, 4]` (with spaces).
Node `JSON.stringify([1,2,3,4])` produces `[1,2,3,4]` (no spaces).

When comparing Node output to Python expected values, use `json.loads()` on both sides.
Never string-compare JSON output directly.

## JS shorthand properties in string-search tests

When writing Python tests that search Node.js source for JS object property patterns,
remember that Node.js uses shorthand: `{ mode: builderMode }` not `{ "mode": builderMode }`.
Testing for `'"mode"'` in source will FAIL even when `mode:` is present and correct.
Use `mode:` (shorthand) not `'"mode":'` (string key) when searching source for JS object properties.

## Workspace helper pattern — proved effective

The workspace helper `a-eyes/scripts/a-eyes-workspace-helper.mjs` was used by:
- build-harness.mjs (already patched in item 1)
- aeyes-launch-builders (NOT yet patched — still has /Users/max/)
- aeyes-iterm-launch-plan (NOT yet patched — still has /Users/max/)

The pattern works. Each workstream script should import it.
But note: these launcher scripts were NOT patched in this session (item 4 was builder handoff consolidation, not path patching).
The `test_builder_harness_imports_workspace_helper` test passes; equivalent tests for the launcher scripts would fail.

## Test file location

tests/ sits at repo root `/Users/max/Documents/Code/a-eyes_mk2/tests/`.
Contains: `test_workspace_config.py`, `test_scripts_path_safety.py`, `test_workspace_helper.py`, `test_builder_handoff.py`.
All 28 tests pass.

## Relevant files

- a-eyes-workstreams/02-builder-harness-a-eyes/scripts/build-harness.mjs
- a-eyes-workstreams/06-alfred-iterm-launcher/bin/aeyes-launch-builders
- a-eyes-workstreams/06-alfred-iterm-launcher/bin/aeyes-iterm-launch-plan
- a-eyes/scripts/a-eyes-workspace-helper.mjs