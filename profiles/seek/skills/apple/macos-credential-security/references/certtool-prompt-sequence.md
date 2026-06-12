# certtool c — full interactive prompt sequence (macOS 26)

`/usr/bin/certtool c` creates a keypair + self-signed certificate in one command, but it's interactive. Here is the complete non-interactive invocation:

```bash
printf "Label\nr\n2048\ny\ns\n2\ny\nCN\n\n\n\n\n\ny\ny\n" | certtool c k=<keychain-path> x=a
```

## Prompt sequence

| # | Prompt | Input | Notes |
|---|--------|-------|-------|
| 1 | "Enter key and certificate label:" | `<Label>` | e.g. "Hermes Dev" |
| 2 | "Select key algorithm by letter:" | `r` | RSA |
| 3 | "Enter key size in bits or CR for default:" | `2048` | or blank for default |
| 4 | "OK (y/anything)?" | `y` | Confirm algorithm |
| 5 | "Enter cert/key usage (s=signing, b=signing AND encrypting, d(derive AND sign):" | `s` | Signing only |
| 6 | "Select signature algorithm by letter:" | `2` | RSA with SHA256 |
| 7 | "OK (y/anything)?" | `y` | Confirm sig algorithm |
| 8 | "Common Name (e.g, www.apple.com):" | `<CN>` | e.g. "Hermes Dev" |
| 9 | "Country (e.g, US):" | `<blank>` | |
| 10 | "Organization (e.g, Apple, Inc.):" | `<blank>` | |
| 11 | "Organization Unit:" | `<blank>` | |
| 12 | "State/Province:" | `<blank>` | |
| 13 | "Email Address:" | `<blank>` | |
| 14 | "Is this OK (y/anything)?" | `y` | Confirm RDN |
| 15 | (Potential additional confirmation) | `y` | |

## Critical pitfall

On macOS 26, `certtool c` stores the private key as a **generic keychain item** (class `0x00000010`) rather than a CSSM private key. `security find-identity -p codesigning` returns **0 valid identities** even though the certificate exists. **Do not use `certtool c` for code-signing certificates on macOS 26.**

Use `security import -x` with a PKCS12 instead (see SKILL.md).
