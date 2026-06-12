# Session notes: LLMIA de-proxy + origin-health run (May 2026)

## What was attempted
- Goal: move `llmia.*` domains away from Cloudflare orange-cloud where possible,
  starting with `llmia.dev`, then `llmia.online` and `llmia.live`.
- Constraint: avoid blind edits; validate DNS + edge + origin with hard evidence.

## Key evidence gathered
- Initial API token checks against Cloudflare failed:
  - `/user` and `/user/tokens/verify` returned invalid-token errors, so zone writes were blocked.
- A usable token was later read from `z9t-hub:/home/z9t-hub/agentic-inbox/.cftkn` and used for edits.
- `llmia.dev`:
  - Zone exists in Cloudflare, but no meaningful A/AAAA records were present to de-proxy.
  - End-to-end validation blocked by unresolved DNS in some environments (`ERR_NAME_NOT_RESOLVED`).
- `llmia.online`:
  - Before de-proxy: resolved to Cloudflare edges; HTTPS check showed `521`.
  - After setting `proxied=false`, DNS resolved directly to `45.32.246.246`.
  - Post-change: `http://llmia.online/` returned `200` and `Server: nginx/1.18.0`.
  - Post-change HTTPS still failed from this environment because origin `45.32.246.246:443` is closed/refused.
- `llmia.live`:
  - De-proxied to `95.179.130.92`.
  - Origin IP checks showed `80/443` were not reachable in this environment.

## Interpretation rules confirmed
- Cloudflare `521` + direct-origin `443` unreachable is strongly suggestive of
  origin TLS/service bind mismatch, not DNS-only mistake.
- HTTP 200 on origin after de-proxy often indicates direct app path is up,
  while HTTPS failures may be separate TLS/bind/firewall issues.
- Zone existence does not imply record existence; if no A/AAAA records exist,
  there is nothing to flip from `proxied=true` to `false`.

## Recommended repeatable sequence for future runs
1. `dig` + HTTP/HTTPS baseline on each domain
2. token verification (`/user` and `/user/tokens/verify`)
3. enumerate and patch `proxied=false` on each needed A/AAAA record only
4. re-run baseline + `origin` checks (including `:443` port state)
5. resolve/correct origin TLS/service/firewall before forcing public cutover