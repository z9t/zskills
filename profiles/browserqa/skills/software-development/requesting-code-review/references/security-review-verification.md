# Security code review: independently verify review findings

Use this reference when reviewing security-sensitive tools, especially when the user pastes another agent's `/code-review` output.

## Core rule

Treat pasted review findings and subagent summaries as hypotheses. Confirm each high-severity item against current source and, when practical, with a targeted reproduction. Mark stale or false findings explicitly.

## Review workflow

1. Establish current scope:
   - repository root
   - branch
   - current changed/untracked state
   - relevant source/test layout
2. Read the exact files/lines claimed by the review.
3. Classify each finding:
   - confirmed current issue
   - directionally right but imprecise
   - stale/false in current source
   - unverified
4. For security issues, create tiny safe repros using synthetic placeholders. Avoid pasting real keys or PEM material; construct dangerous-looking strings dynamically if terminal guards would trigger.
5. Run existing quality gates, but do not let green tests erase confirmed bypasses.
6. Ask parallel reviewers only for additional hypotheses; verify their claims before finalizing.
7. In the final review, include both confirmed issues and false/stale claims from the pasted review.

## Auth/secrets-tool review checklist

For credential-handling tools, prioritize:

- failure-path stderr/stdout leaks before known secret values are registered
- redaction helpers that recurse incorrectly or only redact strings under sensitive keys
- drift between multiple secret-shape marker sets
- deny-list preflight scanners that skip binary, non-UTF8, oversized, JSON/YAML, or escaped forms
- release scanners that scan only the first N bytes
- backups of secret-bearing files written without hardened permissions
- env-file injection via unescaped config values containing newlines
- malformed unrelated remote entries causing total resolution failure
- audit leak guards that use raw substring matching and fail on short/common secret values

## Evidence pattern from session

In auth-dish review, the pasted review was mostly real but one claim was stale: missing/None Bitwarden values were no longer coerced to string `"None"`; current code raised instead. The useful pattern was to reproduce confirmed failures directly:

- fake `bw_env` client raising an exception containing synthetic token-shaped text proved failure-path stderr leakage
- temporary release artifact directory proved JSON-escaped private key, NUL-byte, UTF-16, narrow provider-token, and Authorization-regex bypasses
- `safe_dict({'token': ['raw'], 'private_key': 'raw', 'api_key': 'raw'})` proved redaction drift

Report the false/stale claim too. It increases trust. The matrix reveals itself through contradiction.
