---
name: site-infrastructure-audit
description: >-
  Fast, repeatable checks for site availability and edge/origin health (DNS,
  HTTP(S), TLS, Cloudflare proxy behavior, and direct-origin probes).
category: devops
tags:
  - dns
  - cloudflare
  - tls
  - site-health
  - availability
  - debugging
  - cdn
  - origin
---

# Site Infrastructure Audit (DNS + Edge + Origin)

A class-level operational playbook for quickly assessing whether a domain is
reachable, correctly pointed, and healthy behind CDN/proxy layers like Cloudflare.

## When to use
- You need a fast triage of site outage symptoms before deeper app debugging.
- You are checking DNS target, CDN/proxy, and origin availability in one pass.
- You need a reusable baseline before changing DNS records, TLS settings, or
  firewall/IP allowlists.

## Core loop
1. **Validate identity/token first (if using API paths).**
   - If using Cloudflare/hosting APIs, verify credentials before DNS work.
   - Quick sanity probes:
     - `GET /user`
     - `GET /user/tokens/verify`
   - Typical invalid-token response patterns:
     - `9109 Invalid access token`
     - `1000 Invalid API Token`
2. **Resolve DNS**
   - Confirm current A/AAAA records from the runtime you care about.
   - Compare with expected origin/edge target if you have one.
3. **Probe HTTP/HTTPS behavior at domain**
   - Record:
     - status code
     - final URL (redirect chain)
     - server header
     - content-type and response size
4. **Check TLS cert for HTTPS domain**
   - Confirm cert is present and matches expected hostnames.
5. **Probe direct origin IP (if known)**
   - Check plain HTTP/HTTPS reachability to validate backend pathing and firewall.
6. **Interpret cloud-provider codes**
   - `521` from Cloudflare often means an origin problem (service down/misrouted/network/security),
     not necessarily domain/DNS failure.
   - `403` on raw IP often means the host is not meant to answer directly (IP-filtering,
     access policy, reverse-proxy-only config).
7. **Record result and next action**
   - Keep per-domain findings in `references/<topic>.md` notes.

## Common interpretation patterns

- **Domain resolves to Cloudflare edge IPs** + HTTPS returns 521
  - Likely DNS is intentionally proxied.
  - Investigate origin connectivity, origin firewall, backend service binding, and HTTPS on origin.
- **Domain unresolved** (`NXDOMAIN`/name resolution failure)
  - DNS zone missing, broken registrar setup, or typo.
- **Raw expected IP reachable on 80 but not 443**
  - Backend may not expose HTTPS directly (common when behind CDN/reverse proxy).

## One-click script

Use:
```bash
python ~/.hermes/skills/site-infrastructure-audit/scripts/domain_audit.py \
  --target example.com:203.0.113.10 \
  --timeout 20
```

The script emits a compact JSON array for downstream processing and includes
DNS, HTTP(S), TLS, and origin-port status.

## De-proxying playbook (Cloudflare `proxied` -> DNS-only)

Use this sequence when migrating hostnames from Cloudflare orange-cloud proxy to
DNS-only:

1. **Preflight API credentials once**
   - Call token verification endpoints and keep explicit output in references.
   - Never proceed with DNS edits if auth is invalid.
   - If scope is insufficient, stop and request a token with `Zone > DNS: Edit`.

2. **Build per-domain baseline before edits**
   - Run:
     - `dig`/`nslookup` (A/AAAA)
     - `curl -I http://<domain>/`
     - `curl -I https://<domain>/`
     - TLS cert inspection for HTTPS hostname
     - direct origin reachability (if expected IP is known)

3. **Identify authoritative DNS records**
   - Locate the A/AAAA record IDs, including apex + `www` if present.
   - Record current `proxied` state, TTL, and target values.

4. **Patch only `proxied` flag per record first**
   - Do not change target IP/TTL unless migration requires it.
   - Keep other fields stable for a minimal blast-radius change.

5. **Post-flight verification (mandatory)**
   - Repeat baseline checks after a short TTL interval (and DNS propagation window).
   - Confirm `A/AAAA` answers now match expected origin IPs (not Cloudflare edges).
   - Confirm direct HTTP/HTTPS behavior now reflects edge removal.

6. **Classify outcomes before touching app/firewall**
   - If HTTPS was `521` under proxy and origin `443` is refused/blocked, prioritize origin HTTPS and service binding before DNS edits.
   - If DNS is unresolved, treat as registrar/zone publication issue (not CDN-edge).

### Script and reference pointers
- `scripts/domain_audit.py` — deterministic multi-domain audit script.
- `references/session-notes.md` — prior-session heuristics and token/endpoint failures.
- `references/llmia-deproxy-session.md` — worked example: `llmia.*` de-proxy migration diagnostics and decisions.

## Script and reference pointers
- `references/session-notes.md` — session-derived diagnostic patterns and examples.
- `scripts/domain_audit.py` — deterministic multi-domain audit script.

## Pitfalls
- Don’t assume a claimed “points to IP” is currently authoritative DNS data.
  CDN/proxy layers (e.g. Cloudflare) can mask the backend IP while still claiming
  an origin in a different UI field.
- Don’t treat API auth failures as platform-down states.
  Most failures are token/permission scope issues.
- Zones may exist without A/AAAA records; de-proxying impossible until records are present.
- DNS-only domains can resolve in one environment and still fail in another due
  propagation or resolver caching—recheck from at least one public DNS resolver.
- Don’t inspect only one protocol. Always validate HTTP and HTTPS separately.
- Don’t rely on screenshot/browser checks alone; resolve + direct socket/TLS checks are
  required for edge/origin separation.

## Optional extended workflow
- If `521`/edge errors persist after de-proxy:
  1. validate backend service is running
  2. confirm origin IP allows inbound from Cloudflare ranges if any restrictions exist
  3. confirm origin cert/key/cipher policy on 443 (or terminate TLS elsewhere if 80 only)
  4. review WAF/firewall and bot protections for health endpoint behavior

## Session memory anchors (non-exhaustive)
- A malformed/expired token produced Cloudflare errors `9109` and `1000` in prior checks.
- `llmia.online` showed Cloudflare edge IPs and HTTPS 521 with valid SAN cert,
  while direct origin HTTPS (`45.32.246.246:443`) was refused, hinting at an origin/service mismatch.
- `llmia.dev` can exist as a zone with no record set; token can verify zone read access but
  “no editable A/AAAA record” remains a separate blocker until records are created.
