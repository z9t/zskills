# Local security review patterns: secrets tooling and artifact preflights

Use this reference when a user asks for `/code-review <local-project>` or a local full-file review, especially for auth/secrets tooling where there may be no clean PR diff.

## Review shape that worked

1. Establish scope from the local project path, but do not trust the repository root if the project is nested under a larger home repo. Prefer direct project paths and `src/` file enumeration over broad `git status` noise.
2. If there is no clean diff, state the scope as a full-file review of the relevant source tree.
3. Use independent reviewer angles when the code is security-critical:
   - secret leak paths and stderr/log sinks
   - redaction helper behavior
   - release/package preflight bypasses
   - cross-file data flow from secret retrieval to output/exec
   - reliability/DoS cases from malformed external state
4. Independently verify top findings against source before reporting. Run minimal probes where safe.
5. Report only confirmed findings with file, line, impact, failure scenario, and countermeasure.

## High-value probes for secrets/auth tools

### Redaction helpers

Check whether a “safe” formatter carries sensitivity through containers:

```python
safe_dict({
    "token": ["rawsecretvalue"],
    "private_key": "rawpem",
    "password": {"primary": "pw123456"},
})
```

A safe formatter should redact all descendant scalar values under sensitive keys and include markers such as `private_key`, `signing_key`, `credential`, `access_key`, and `client_secret`.

### Resolution-failure leak paths

When a CLI catches exceptions before secrets are fully resolved, known-secret redaction lists may still be empty. Inject a fake client that raises an exception containing token-like material and capture stderr. The bug is real if raw material is printed.

### Artifact/preflight scanners

Deny-list scanners often fail open. Probe these bypass classes:

- one NUL byte plus printable secret text
- invalid UTF-8 byte plus printable secret text
- secret after the scan byte limit
- JSON/YAML colon assignments such as `{"api_key":"..."}` and `api_key: ...`
- prefixed env names such as `AUTH_DISH_ACCESS_TOKEN` and `AWS_SECRET_ACCESS_KEY`
- JSON-escaped PEM markers with escaped `\n`
- case variants for filesystem-sensitive artifacts on macOS

Avoid pasting real-looking private key blocks into terminal commands. Construct sensitive markers from string fragments if local guards would block the command.

### Migration/backups

If a tool backs up secret-bearing files, verify the backup mode. A common bug is a source `.env` at `0600` becoming a backup at `0644` because `Path.write_text()` used the process umask.

### Environment injection

If a secrets tool overlays resolved secrets into a child environment, test reserved variables such as `PATH`, `PYTHONPATH`, `DYLD_*`, `LD_*`, `HOME`, and `SHELL`. Default behavior should deny process-control variable names unless explicitly allowed.

### External inventory parsing

If a client lists all external secrets before filtering, check whether one malformed/unrelated external entry can abort resolution for every profile. Filter raw entries by target profile before strict parsing.

## Reporting standard

For security-critical local reviews, concise JSON-like bullets are useful, but include a short verdict and verified command output. Do not stop at subagent self-reports; verify the top claims yourself before finalizing.