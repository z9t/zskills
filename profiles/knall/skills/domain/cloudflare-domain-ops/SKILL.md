---
name: cloudflare-domain-ops
description: Operate Cloudflare domains and related mail/security setup. Use when Codex needs to add or audit Cloudflare zones, nameservers, DNS records, proxied CNAMEs, Cloudflare Tunnel ingress, Access applications and service-token policies, Email Routing, redirect rules, or Proton Mail custom-domain DNS records; especially for multi-domain migrations from Namecheap/GoDaddy to Cloudflare.
---

# Cloudflare Domain Ops

## Overview

Use this skill for Cloudflare operational work where correctness depends on API permissions, nameserver state, DNS propagation, Access hostname binding, or Cloudflare Tunnel ingress. Prefer API reads before writes; never guess nameservers, zone IDs, Access audience tags, or tunnel targets.

## Operating Rules

- Do not print API tokens, service-token secrets, tunnel run tokens, or OAuth refresh tokens. Redact with `***` if displaying config.
- Verify the current Cloudflare API token against the operation, not just by a generic token verify endpoint. Account API tokens can fail `/user/tokens/verify` while still working for account APIs.
- Use the Cloudflare API as source of truth for zone status, nameservers, DNS record IDs, Access app IDs, service-token IDs, and tunnel IDs.
- Treat registrar nameserver changes as user/manual unless registrar credentials/tools are explicitly available.
- After an interrupted turn, check for leftover long-running setup scripts before retrying.
- When a retry must be idempotent, read existing resources first and update by ID rather than blindly creating duplicates.

## Workflow

1. **Discover credentials and scope**
   - Prefer the project’s existing token file/env file when the user has established one.
   - Confirm account ID and zone IDs by API.
   - If an operation returns `Authentication error`, identify the exact missing permission by endpoint category: zone create, DNS write, Access apps/policies, service tokens, or tunnel configuration.

2. **Add zones**
   - Add domains as `type: "full"` zones under the account.
   - Read back `status`, `name_servers`, and `original_name_servers`.
   - If Cloudflare returns a pending-zone limit, have the user activate existing pending zones by changing registrar nameservers, then retry remaining zones.
   - Do not assume all domains get the same Cloudflare nameserver pair.

3. **Nameserver cutover**
   - Namecheap: use Domain List -> Manage -> Domain tab -> Nameservers -> Custom DNS. Do not use Advanced DNS NS records or Personal DNS Server for delegation.
   - GoDaddy: update domain nameservers to Cloudflare’s assigned pair.
   - Recheck Cloudflare zone status until `active`.

4. **DNS records**
   - For tunnels, create proxied CNAMEs to `<tunnel-id>.cfargotunnel.com`.
   - For redirects, use Cloudflare Redirect Rules or a Worker/Pages redirect; do not rely on registrar forwarding after nameserver cutover.
   - For mail, wait for Proton-provided verification/DKIM values. Do not invent DKIM CNAMEs.

5. **Cloudflare Tunnel**
   - A DNS CNAME alone does not route to different local services. Tunnel ingress must map each hostname to the correct local service.
   - Preserve existing ingress entries when adding new ones.
   - Include a final fallback such as `{ service: "http_status:404" }`.
   - If token-mode/dashboard-managed tunnel config updates fail, request Cloudflare Tunnel Read/Write permission or have the user add ingress in the dashboard.

6. **Cloudflare Access**
   - Access apps are hostname-bound. Protect every hostname explicitly or use a wildcard app if that is intentional.
   - For MCP/service clients, use a `non_identity` Allow policy including the relevant service token.
   - A 403 with `cf-access-domain` and `cf-access-aud` headers is expected when testing without service-token headers; it confirms Access is protecting the host.
   - Store service-token client ID/secret locally with `0600` permissions and do not rotate secrets on ordinary retries.

7. **Proton Mail custom domains**
   - Add the domain in Proton first, then add Proton’s DNS records in Cloudflare.
   - Create sending addresses before MX cutover for send/receive domains.
   - For receive-only domains, decide between explicit addresses and catch-all. Catch-all still requires the domain to be set up in Proton.
   - MX changes affect new mail only; historical mail migration is separate.

## Verification

- Zone status: query `/zones?name=<domain>`.
- DNS record existence: query `/zones/<zone_id>/dns_records?name=<fqdn>`.
- Public DNS: `dig +short <fqdn> @1.1.1.1`.
- Access protection: `curl -I https://<fqdn>` should show Access headers or a protected response when no service-token headers are sent.
- Tunnel origin: after Access auth is satisfied, test that each hostname reaches the intended local port.

## Resources

- `references/checklists.md`: concise checklists and permission mapping.
- `scripts/cloudflare_api.mjs`: small reusable Cloudflare API helper for zone/DNS reads and idempotent CNAME creation.
