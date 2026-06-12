# Security hardcoded-path removal with TDD

Use this pattern when removing user-specific secret paths, credential-file fallbacks, or other unsafe production shortcuts.

## Pattern

1. Add a narrow regression test first.
   - For compiled languages where the behavior is private or hard to trigger safely, a source-level guard is acceptable for security literals.
   - Assert the forbidden literals are absent from production source, e.g. `.deepseek`, `secrets.json`, `/Users/max`, or a legacy credential path.
   - Keep the guard scoped to production source where possible so the test itself may mention the forbidden string without failing repository-wide search.

2. Run the focused test and confirm RED.
   - The failure should point to the unsafe literal or fallback, not to a typo or missing fixture.

3. Remove the unsafe path by failing closed rather than replacing it with another ad-hoc path.
   - If a proper credential store already exists, route through that store.
   - If the proper flow is not yet wired, disable the action with a clear status/error message until the credential flow is implemented.
   - Do not silently read secrets from another developer-local file.

4. Update expected paths to be portable.
   - In Python, prefer `Path.home() / "Library" / "Keychains" / "login.keychain-db"` over `/Users/<name>/...`.
   - Tests should compare against the derived path rather than hardcoding the current user.

5. Verify both behavior and absence.
   - Run the focused regression test.
   - Run the full project test suite.
   - Search production source for the forbidden literals, excluding the regression test if it intentionally names them.

## Pitfalls

- Do not merely move a credential path from one hardcoded location to another.
- Do not keep legacy secret-file fallbacks alive for convenience once they are identified as a shipping blocker.
- Do not make repository-wide forbidden-string checks if the regression test itself must contain the forbidden string; scope the check to production paths.
- If a live action depended on the unsafe path, prefer fail-closed messaging until the secure credential flow is deliberately implemented.
