# Security CLI audit hardening pattern

Use this reference when a security-focused CLI project has just been reviewed and the next task is to turn findings into a bounded, verified hardening slice rather than a broad rewrite.

## Durable pattern

1. Preserve product-stage boundaries.
   - If the project is Stage 0 / proof-of-concept, prefer closing concrete safety/tooling gaps over starting daemon/product evolution.
   - Do not turn reviewer observations into broad architecture work unless the user explicitly asks.

2. Pick a narrow, high-leverage slice from audit findings.
   Good first slices for credential/security CLIs:
   - Remove hardcoded user paths or secret locations.
   - Delete obsolete credential parsing paths that no longer match the documented secret model.
   - Add structured diagnostics with redaction gates.
   - Add lint/type/coverage/CI gates if absent.

3. Treat secret redaction as a testable invariant.
   - Add tests proving repr/str/error/debug/CLI output do not include synthetic secret values.
   - Use synthetic canary secrets in tests and search production source to ensure they do not appear there.
   - Debug output should expose metadata only: event, status, stage, profile/key counts, sanitized errors.

4. Prefer replacing ad-hoc stderr prints with structured diagnostic events.
   - JSON-lines stderr is a simple Stage 0 compromise.
   - Gate verbose diagnostics behind --debug/--verbose.
   - Ensure failure paths use the same sanitizer as success paths.

5. Convert tool-quality gaps into enforceable gates.
   For Python security CLIs, add or verify:
   - ruff configuration and CI invocation
   - mypy/pyright configuration and CI invocation
   - pytest-cov coverage threshold
   - CLI help smoke checks for entry points

6. Verify in three layers before reporting completion.
   - Full validation command, e.g. make validate.
   - Direct test suite, e.g. python -m pytest -q.
   - Source searches for removed risky patterns and synthetic test secret strings.

## Pitfalls

- Do not echo real credential values, recovery phrases, or token contents when reporting results.
- Do not preserve legacy secret shapes merely because tests cover them; if docs and architecture superseded the path, delete it and add a regression guard.
- Do not claim git/commit status without checking the repository root; nested project folders may live inside a broader git tree.
- Do not capture environment-specific missing-tool failures as durable rules. Capture the gate/config pattern instead.
