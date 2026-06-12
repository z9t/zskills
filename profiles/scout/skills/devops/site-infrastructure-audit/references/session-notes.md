# Session notes: site checks (May 2026)

- User provided Cloudflare API token (`cfat_...`) and user id, asked for site checks.
- Validation probes against Cloudflare API (`/user`, `/zones`, `/user/tokens/verify`) returned token-invalid responses:
  - `9109 Invalid access token`
  - `1000 Invalid API Token`
  - Conclusion: token was not usable for API operations.

- Domain behavior observed:
  - `llmia.dev` did not resolve from the environment (`ERR_NAME_NOT_RESOLVED`).
  - `llmia.live` checks were attempted but command interrupted before completion.
  - `llmia.online` resolved to Cloudflare edges (`104.21.60.245`, `172.67.202.202`, ...), not `45.32.246.246`.
    - HTTPS `https://llmia.online` => `521` (Cloudflare page/body type `text/html; charset=UTF-8`).
    - HTTP `http://llmia.online` => `200`.
    - TLS cert for hostname was valid for `llmia.online` (`*.llmia.online`, `llmia.online`).
    - Direct checks on `45.32.246.246`: HTTPS failed `connection refused`; HTTP returned `403`.
    - Port checks on `45.32.246.246`: `80` reachable, `443` refused.

Diagnostic takeaway:
- Symptom pattern matches "Cloudflare-proxied domain with origin/HTTPS mismatch or backend outage" and should be investigated via provider control panel/origin host health rather than DNS alone.
