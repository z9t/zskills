---
name: test-driven-development
description: "TDD: enforce RED-GREEN-REFACTOR, tests before code."
version: 1.1.0
author: Hermes Agent (adapted from obra/superpowers)
license: MIT
metadata:
  hermes:
    tags: [testing, tdd, development, quality, red-green-refactor]
    related_skills: [systematic-debugging, writing-plans, subagent-driven-development]
---

# Test-Driven Development (TDD)

## Overview

Write the test first. Watch it fail. Write minimal code to pass.

**Core principle:** If you didn't watch the test fail, you don't know if it tests the right thing.

**Violating the letter of the rules is violating the spirit of the rules.**

## When to Use

**Always:**
- New features
- Bug fixes
- Refactoring
- Behavior changes

**Exceptions (ask the user first):**
- Throwaway prototypes
- Generated code
- Configuration files

Thinking "skip TDD just this once"? Stop. That's rationalization.

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Write code before the test? Delete it. Start over.

**No exceptions:**
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete

Implement fresh from tests. Period.

## Red-Green-Refactor Cycle

### RED — Write Failing Test

Write one minimal test showing what should happen.

**Good test:**
```python
def test_retries_failed_operations_3_times():
    attempts = 0
    def operation():
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise Exception('fail')
        return 'success'

    result = retry_operation(operation)

    assert result == 'success'
    assert attempts == 3
```
Clear name, tests real behavior, one thing.

**Bad test:**
```python
def test_retry_works():
    mock = MagicMock()
    mock.side_effect = [Exception(), Exception(), 'success']
    result = retry_operation(mock)
    assert result == 'success'  # What about retry count? Timing?
```
Vague name, tests mock not real code.

**Requirements:**
- One behavior per test
- Clear descriptive name ("and" in name? Split it)
- Real code, not mocks (unless truly unavoidable)
- Name describes behavior, not implementation

### Verify RED — Watch It Fail

**MANDATORY. Never skip.**

```bash
# Use terminal tool to run the specific test
pytest tests/test_feature.py::test_specific_behavior -v
```

Confirm:
- Test fails (not errors from typos)
- Failure message is expected
- Fails because the feature is missing

**Test passes immediately?** You're testing existing behavior. Fix the test.

**Test errors?** Fix the error, re-run until it fails correctly.

### GREEN — Minimal Code

Write the simplest code to pass the test. Nothing more.

**Good:**
```python
def add(a, b):
    return a + b  # Nothing extra
```

**Bad:**
```python
def add(a, b):
    result = a + b
    logging.info(f"Adding {a} + {b} = {result}")  # Extra!
    return result
```

Don't add features, refactor other code, or "improve" beyond the test.

**Cheating is OK in GREEN:**
- Hardcode return values
- Copy-paste
- Duplicate code
- Skip edge cases

We'll fix it in REFACTOR.

### Verify GREEN — Watch It Pass

**MANDATORY.**

```bash
# Run the specific test
pytest tests/test_feature.py::test_specific_behavior -v

# Then run ALL tests to check for regressions
pytest tests/ -q
```

Confirm:
- Test passes
- Other tests still pass
- Output pristine (no errors, warnings)

**Test fails?** Fix the code, not the test.

**Other tests fail?** Fix regressions now.

### REFACTOR — Clean Up

After green only:
- Remove duplication
- Improve names
- Extract helpers
- Simplify expressions

Keep tests green throughout. Don't add behavior.

**If tests fail during refactor:** Undo immediately. Take smaller steps.

### Repeat

Next failing test for next behavior. One cycle at a time.

## Why Order Matters

**"I'll write tests after to verify it works"**

Tests written after code pass immediately. Passing immediately proves nothing:
- Might test the wrong thing
- Might test implementation, not behavior
- Might miss edge cases you forgot
- You never saw it catch the bug

Test-first forces you to see the test fail, proving it actually tests something.

**"I already manually tested all the edge cases"**

Manual testing is ad-hoc. You think you tested everything but:
- No record of what you tested
- Can't re-run when code changes
- Easy to forget cases under pressure
- "It worked when I tried it" ≠ comprehensive

Automated tests are systematic. They run the same way every time.

**"Deleting X hours of work is wasteful"**

Sunk cost fallacy. The time is already gone. Your choice now:
- Delete and rewrite with TDD (high confidence)
- Keep it and add tests after (low confidence, likely bugs)

The "waste" is keeping code you can't trust.

**"TDD is dogmatic, being pragmatic means adapting"**

TDD IS pragmatic:
- Finds bugs before commit (faster than debugging after)
- Prevents regressions (tests catch breaks immediately)
- Documents behavior (tests show how to use code)
- Enables refactoring (change freely, tests catch breaks)

"Pragmatic" shortcuts = debugging in production = slower.

**"Tests after achieve the same goals — it's spirit not ritual"**

No. Tests-after answer "What does this do?" Tests-first answer "What should this do?"

Tests-after are biased by your implementation. You test what you built, not what's required. Tests-first force edge case discovery before implementing.

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests passing immediately prove nothing. |
| "Tests after achieve same goals" | Tests-after = "what does this do?" Tests-first = "what should this do?" |
| "Already manually tested" | Ad-hoc ≠ systematic. No record, can't re-run. |
| "Deleting X hours is wasteful" | Sunk cost fallacy. Keeping unverified code is technical debt. |
| "Keep as reference, write tests first" | You'll adapt it. That's testing after. Delete means delete. |
| "Need to explore first" | Fine. Throw away exploration, start with TDD. |
| "Test hard = design unclear" | Listen to the test. Hard to test = hard to use. |
| "TDD will slow me down" | TDD faster than debugging. Pragmatic = test-first. |
| "Manual test faster" | Manual doesn't prove edge cases. You'll re-test every change. |
| "Existing code has no tests" | You're improving it. Add tests for the code you touch. |

## Red Flags — STOP and Start Over

If you catch yourself doing any of these, delete the code and restart with TDD:

- Code before test
- Test after implementation
- Test passes immediately on first run
- Can't explain why test failed
- Tests added "later"
- Rationalizing "just this once"
- "I already manually tested it"
- "Tests after achieve the same purpose"
- "Keep as reference" or "adapt existing code"
- "Already spent X hours, deleting is wasteful"
- "TDD is dogmatic, I'm being pragmatic"
- "This is different because..."

**All of these mean: Delete code. Start over with TDD.**

## Verification Checklist

Before marking work complete:

- [ ] Every new function/method has a test
- [ ] Watched each test fail before implementing
- [ ] Each test failed for expected reason (feature missing, not typo)
- [ ] Wrote minimal code to pass each test
- [ ] All tests pass
- [ ] Output pristine (no errors, warnings)
- [ ] Tests use real code (mocks only if unavoidable)
- [ ] Edge cases and errors covered
- [ ] For CLI tools, machine-readable modes are tested by parsing them (`cmd --json | python -m json.tool`), not just grepping text output
- [ ] For HTTP/API interactions, use 'responses' lib to mock requests.get (add 'responses' to requirements.txt, use @responses.activate and responses.add for endpoints); for domain validation, use tldextract to extract bare domain from netloc (add 'tldextract' to requirements.txt, get_public_suffix(netloc) for API calls).
- [ ] For measurement/efficiency claims (token savings, compression, speed, cost), tests cover both machine-readable output and a human/demo report; see `references/measurement-benchmarks.md`
- [ ] Release commands include integrity/self-check coverage (`check`, `doctor`, or equivalent) plus version/syntax/package metadata checks

Can't check all boxes? You skipped TDD. Start over.

## When Stuck

| Problem | Solution |
|---------|----------|
| Don't know how to test | Write the wished-for API. Write the assertion first. Ask the user. |
| Test too complicated | Design too complicated. Simplify the interface. |
| Must mock everything | Code too coupled. Use dependency injection. |
| Test setup huge | Extract helpers. Still complex? Simplify the design. |

## Hermes Agent Integration

### Running Tests

Use the `terminal` tool to run tests at each step:

```python
# RED — verify failure
terminal("pytest tests/test_feature.py::test_name -v")

# GREEN — verify pass
terminal("pytest tests/test_feature.py::test_name -v")

# Full suite — verify no regressions
terminal("pytest tests/ -q")
```

### With delegate_task

When dispatching subagents for implementation, enforce TDD in the goal:

```python
delegate_task(
    goal="Implement [feature] using strict TDD",
    context="""
    Follow test-driven-development skill:
    1. Write failing test FIRST
    2. Run test to verify it fails
    3. Write minimal code to pass
    4. Run test to verify it passes
    5. Refactor if needed
    6. Commit

    Project test command: pytest tests/ -q
    Project structure: [describe relevant files]
    """,
    toolsets=['terminal', 'file']
)
```

### With systematic-debugging

Bug found? Write failing test reproducing it. Follow TDD cycle. The test proves the fix and prevents regression.

Never fix bugs without a test.

## Testing Cloudflare Workers (TypeScript)

For TypeScript Cloudflare Workers, test behavior by importing the Worker module directly and calling its `fetch` handler with synthetic `Request` objects plus a small in-memory KV test double. Write failing tests for auth, canonicalisation, list/filter/fetch, validation errors, delete/index updates, secondary records, and any HTML/JSON fallback behavior before implementing the Worker. See `references/cloudflare-worker-tdd.md` for a reusable MemoryKV fixture, pitfalls, and verification loop.

Pitfalls:
- Vitest is not Jest: do not pass `--runInBand`; use `vitest run`.
- Fake KV `list()` must honor `prefix`, or status lookups may accidentally read unrelated keys.
- Verify with `npm ci`, `npm test`, `npm run typecheck`, Wrangler dry-run build, and `npm audit`; prefer package `overrides` over forced Wrangler downgrades for transitive vulnerability fixes.

## Testing ESM / Node.js Modules

When the project under test is a Node.js ESM module (`.mjs` files), Python's `importlib.util` cannot load them — Node ESM and Python import are incompatible type systems. Use this two-layer strategy:

**Layer 1 — Syntax validation** (always runs first):
```bash
node --check /path/to/script.mjs
```
This catches syntax errors without executing anything.

**Layer 2 — Runtime behavior** (exercise the actual module):
```python
import subprocess

def _node_eval(script: str) -> str:
    result = subprocess.run(
        ["node", "--input-type=module", "--eval", script],
        capture_output=True, text=True, timeout=10,
        cwd=WORKSPACE_ROOT,
    )
    if result.returncode != 0:
        raise AssertionError(
            "node --eval failed.\n  stdout: " + result.stdout + "\n  stderr: " + result.stderr
        )
    return result.stdout.strip()
```

Use `file://` URI with absolute path:
```python
script = (
    "import {getRunsRoot} from 'file://" + HELPER_PATH + "'; "
    "console.log(getRunsRoot());"
)
out = _node_eval(script)
```

**Don't use Python to re-implement the module** — tests must exercise the actual system, not a Python re-simulation of it.

## Pitfalls Specific to ESM Testing

**`*/` inside comments**: A path like `a-eyes-workstreams/*/` contains `*/` which prematurely closes a block comment `/* ... */` in Node.js, producing `SyntaxError: Unexpected identifier 'use'`. If your doc comment contains a glob with `*/`, Node's parser hits it before the real comment close. Workaround: rewrite the text (e.g., `(star-glob)` instead of `*/`), or move the glob out of the comment block. See `references/node-esm-tdd-session.md` for the exact trigger seen in a-eyes-workspace-helper.mjs.

**JS shorthand properties in source-search tests**: When writing Python tests that search Node.js source for JS object property patterns, remember Node.js uses shorthand: `{ mode: builderMode }` not `{ "mode": builderMode }`. Searching for `'"mode"'` in source will fail even when `mode:` is present. Use the shorthand form (`mode:`) not the string key form (`'"mode":'`) when verifying JS object properties via text search. See `references/node-esm-tdd-session.md`.

**JSON serialization whitespace**: `JSON.stringify([1,2,3,4])` produces `[1,2,3,4]` (no spaces), not `[1, 2, 3, 4]`. When comparing Node output against Python `json.dumps()` output, use `json.loads()` on both sides rather than string comparison.

**Env var override tests**: Set env vars in the `subprocess.run(..., env={**os.environ, "KEY": "value"})` call, not via `os.environ["KEY"] = value` in the parent process — the subprocess inherits the modified environment correctly that way.

## Security Regression Tests for Filesystem CLIs

For local CLI tools that read/write manifests, inboxes, payloads, artifacts, or decoded files, the happy-path smoke test is not enough. Add adversarial regression tests before completion:

- Reject path traversal in names/IDs/manifest paths (`../../escape`, absolute paths).
- Refuse symlink payloads/attachments on write and re-check symlinks on read/decode/cat.
- Treat manifest fields as untrusted, especially `payload.path`, artifact paths, `bytes`, `sha256`, names, summaries, and media types.
- Bound and sanitize every terminal-rendered field, not just payload previews.
- Normalize CR/LF/TAB/control characters to prevent pasted-output/log injection.
- Verify secret-looking values are redacted in `inspect`, `cat`, and decoded summaries.
- Verify binary artifacts are never printed and payloads/attachments are never executed.
- Treat inbox/index/pointer files as untrusted: tests should prove listing commands derive canonical paths from validated IDs instead of trusting stored `manifest_path`/absolute paths.
- For content-addressed stores, pre-create poisoned store objects before the test: symlinks, wrong-hash regular files, symlinked parent dirs, and hardlinked shared objects. Verify the CLI refuses or safely copies rather than letting one artifact mutate the canonical store or another message.

Write these as regression tests for each issue found during review, then keep them in the smoke suite. See `references/filesystem-cli-security-regressions.md` for concrete recipes.

## Measurement / Efficiency Benchmark Tests

When the feature is meant to prove token savings, compression, latency, cost reduction, or other efficiency claims, build the measurement harness as part of TDD rather than as marketing copy after the fact.

- Define the naive baseline and optimized workflow in code/tests.
- Emit JSON for regression tracking and Markdown for demos/sales/release notes.
- Use stable approximate estimators when exact provider billing is unavailable, and label them clearly.
- Report aggregate metrics and pitch lines, but do not print raw sensitive payload/artifact content.
- Keep an example report in docs when it helps explain the value proposition.

See `references/measurement-benchmarks.md` for the pattern and checklist.

## Testing Anti-Patterns

- **Testing mock behavior instead of real behavior** — mocks should verify interactions, not replace the system under test
- **Testing implementation details** — test behavior/results, not internal method calls
- **Happy path only** — always test edge cases, errors, and boundaries
- **Brittle tests** — tests should verify behavior, not structure; refactoring shouldn't break them

## Final Rule

```
Production code → test exists and failed first
Otherwise → not TDD
```

No exceptions without the user's explicit permission.
