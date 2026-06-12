# Keychain File-Fallback Pattern

When macOS keychain is unavailable (sandboxed terminal, missing entitlements, user canceling prompts), a file-based fallback keeps the app working.

## Pattern

```swift
struct TokenStore {
    let service = "com.example.app.token"
    let fileURL: URL  // e.g. ~/Library/Application Support/app/.token

    func read() throws -> String? {
        // Try keychain first
        if let token = try? keychainRead() { return token }
        // Fallback: read from file
        return try? String(contentsOf: fileURL, encoding: .utf8)
    }

    func write(_ token: String) throws {
        // Try keychain first, silently fall back to file
        if (try? keychainWrite(token)) == nil {
            try Data(token.utf8).write(to: fileURL, options: .atomic)
        }
    }
}
```

## When to use

- App runs in sandbox without keychain entitlements
- Users consistently cancel keychain access prompts
- Deployment to machines where keychain setup is unreliable
- Development builds that don't have proper code signing

## File permissions

Set mode 0600 on the token file: `chmod 600 ~/Library/Application\ Support/app/.token`

## Preference

Keychain is still the right primary store — it's encrypted at rest. The file fallback is a pragmatic workaround for environments where keychain access breaks. Both paths should be tried in order: keychain → file.
