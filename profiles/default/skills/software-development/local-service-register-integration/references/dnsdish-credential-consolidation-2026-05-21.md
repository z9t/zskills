# DNSDish credential consolidation notes — 2026-05-21

Use this as a compact pattern for apps where UI reads Keychain but credentials also exist in local `.env` / `.auth` folders.

## Observed source/target split

DNSDish had credentials on disk, but the app showed providers as unconfigured because runtime checks only looked in macOS Keychain.

Secret source conventions checked without printing values:

- Project auth: `/Users/max/Documents/Code/DNSdish/assets/.auth/.env`
- User auth drop: `/Users/max/Documents/.auth/`
- Clean Cloudflare env: `/Users/max/Documents/.auth/inbox/cloudflare-clean.env`
- App state: `/Users/max/Library/Application Support/dnsdish/`
- Optional dot-dir: `/Users/max/.dnsdish`

Runtime target services used by the app:

- Service register: `dev.a0k.dnsdish.token` / account `DNSDISH_TOKEN`
- Cloudflare: `dev.a0k.dnsdish.cloudflare.api-token` / account `DNSDISH_TOKEN`
- Namecheap API user: `dev.a0k.dnsdish.namecheap.api-user` / account `DNSDISH_TOKEN`
- Namecheap API key: `dev.a0k.dnsdish.namecheap.api-key` / account `DNSDISH_TOKEN`
- GoDaddy API key: `dev.a0k.dnsdish.godaddy.api-key` / account `DNSDISH_TOKEN`
- GoDaddy API secret: `dev.a0k.dnsdish.godaddy.api-secret` / account `DNSDISH_TOKEN`
- Vultr: `dev.a0k.dnsdish.vultr.api-token` / account `DNSDISH_TOKEN`

## What to report

Report only:

- file exists/missing
- file mode
- parsed key names / labels
- source present vs missing
- Keychain present vs missing

Never report:

- actual values
- bearer tokens
- account IDs if they are user-sensitive in context
- OAuth token blobs
- full unstructured secret dump lines

## Practical findings from this session

- `/Users/max/Documents/.auth/inbox/cloudflare-clean.env` was a clean shell-env source with `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`, and `CLOUDFLARE_BROWSER_RENDERING_TOKEN`; this is the preferred Cloudflare import source.
- `/Users/max/Documents/Code/DNSdish/assets/.auth/.env` existed and contained Namecheap, GoDaddy, and Cloudflare-labeled material, but it was not shell-env shaped. Treat it as manual or parse only with exact label anchors.
- `/Users/max/Library/Application Support/dnsdish/` contained app state (`config.json`, `websites.json`), not provider secrets.
- `/Users/max/.dnsdish` was absent.
- Disk credentials alone did not satisfy app configuration because the Swift app checked Keychain services.

## Recommended reusable scripts for this class

1. `scripts/dnsdish-credential-status.py`
   - source presence and key-name inventory
   - Keychain existence checks via `security find-generic-password`
   - no secret output

2. `scripts/dnsdish-import-credentials.py`
   - dry-run by default
   - `--apply` required to write Keychain
   - imports only unambiguous mappings
   - never echoes imported values

3. `scripts/dnsdish-qa-smoke.sh`
   - runs Swift, Worker, Linux gates
   - runs credential-status script
   - treats dirty tree as warning unless strict mode

## Permission tightening

For local secret sources, include:

```bash
chmod 600 /Users/max/Documents/Code/DNSdish/assets/.auth/.env
chmod 600 /Users/max/Documents/.auth/inbox/cloudflare-clean.env
```

Do not capture the existence of these specific paths as universal facts for other projects; capture the pattern: source discovery -> exact runtime target mapping -> dry-run import -> QA status.
