# Swift Package TDD patterns

Use this when implementing Swift Package features in DNSDish or similar macOS Swift projects.

## RED: add the XCTest first

Create the smallest behavior test under `Tests/<Target>Tests/` before adding production types.

Example command:

```bash
swift test --filter DNSCredentialResolverTests
```

A good RED failure for a new boundary is a compile failure for the missing public type or protocol, e.g. `cannot find 'DNSCredentialRequest' in scope`. That proves the test is ahead of production code.

## GREEN: add the narrowest production slice

Add only the types required by the test. For credential/security boundaries, prefer protocol-first models and fake implementations before any live adapter.

Typical security assertions:

- request/status metadata round trips through `Codable`
- resolved live credential wrappers do not conform to `Codable` or `Encodable`
- resolved live credential wrappers do not conform to `CustomStringConvertible`
- `String(describing:)` does not reveal synthetic secret values
- tests use obviously fake values such as `test_cloudflare_token_DO_NOT_USE`

## Verify

Run the specific filter first, then the full suite:

```bash
swift test --filter <NewTestClassName>
swift test
```

For scoped commits in dirty repos, stage only the new production/test files and verify whitespace on the staged diff:

```bash
git diff --cached --check
```

## Pitfalls

- Do not touch Keychain, Bitwarden, `.env`, real auth-dish, or DNS provider APIs while building the synthetic boundary.
- Do not make the secret wrapper `Codable`, `Encodable`, or `CustomStringConvertible` merely to improve debug output.
- In repositories with many unrelated WIP files, commit only the scoped files you changed for this TDD slice.
