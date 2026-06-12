# Filesystem CLI Safety Checklist

Use this when planning local CLI tools that read/write user-controlled files, manifests, inboxes, artifact stores, or decoded outputs.

## Threat model to include in plans

Even a local-only CLI can be attacked or confused by hostile packet contents, manually edited manifests, symlink tricks, or pasted terminal output. Treat manifest and payload fields as untrusted unless the command generated them in the same process.

## Required adversarial tests

Add smoke/regression tests for:

1. Path traversal in user-controlled path components
   - Agent/user names like `../../escape`.
   - Message IDs like `../../escape`.
   - Manifest paths like `../../outside-secret.json`.
   - Absolute paths like `/tmp/secret.json`.

2. Symlink handling
   - Refuse symlink payloads on send.
   - Refuse symlink attachments on send.
   - Re-check symlinks during read/decode/cat, not only during send.

3. Manifest-controlled reads
   - Do not trust `manifest.payload.path` or artifact paths.
   - Normalize and resolve paths before opening.
   - Ensure resolved paths remain under the expected message directory.
   - For v0 designs, prefer exact allowlists like `payload.json` over broad relative-path acceptance.

4. Bounded terminal output
   - Malformed manifests can set `bytes`, `sha256`, names, paths, summaries, and media types to huge strings.
   - Apply bounded/sanitized rendering to every manifest-derived field, not only payload preview.
   - Consider both per-field limits and overall output budgets.

5. Paste-safe output and log injection
   - Strip or normalize CR/LF/TAB/control characters from all untrusted terminal-rendered fields.
   - Test hostile fields such as `name: "good.txt\nINJECTED: bad"`.
   - Grep for injected lines beginning at column 1, e.g. `^INJECTED-`.

6. Secret redaction
   - Test key-value strings in summaries/context like `password=hunter2`, `token=abc123`, `secret:abc123`.
   - Test JSON keys like `api_key`, `token`, `password`, `secret`.
   - Verify `inspect`, `cat`, and decoded summaries do not leak them.

7. No raw binary/no execution
   - Confirm binary artifacts are listed by path/hash only.
   - Confirm no command executes payloads or attachments.

## Review loop recommendation

After the happy-path smoke test passes, dispatch or perform an adversarial review specifically asking for:

- path traversal/read primitives,
- symlink bypasses,
- manifest-field trust bugs,
- terminal output injection,
- unbounded output,
- secret leakage.

Do not mark the CLI complete until this review passes and the regressions are in the smoke test.