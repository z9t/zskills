# Cloudflare Domain Ops Checklists

## Permission Mapping

Use endpoint failures to identify missing token scope:

- `POST /zones`: account permission to create/add zones.
- `/zones/<zone>/dns_records`: Zone DNS Read/Write for the target zone or all zones.
- `/zones/<zone>/dns_records` returning `{"code": 10000}` on a `cfat_...` token means the token is zone-scoped and lacks write permission. Fix: obtain a legacy global API key (X-Auth-Key) or create a new custom token with `Zone:DNS:Edit`.
- `/accounts/<account>/access/apps`: Access Apps and Policies Read/Write.
- `/accounts/<account>/access/service_tokens`: Access service token read/create/rotate permission.
- `/accounts/<account>/cfd_tunnel`: Cloudflare Tunnel / Zero Trust tunnel read/write.
- `/accounts/<account>/cfd_tunnel/<id>/configurations`: tunnel configuration write.

Generic `Authentication error` can also mean the token has a Client IP filter that does not match the machine's outbound IP. Check with `curl -s https://api.ipify.org`.

## Zone Migration

1. Add the zone to Cloudflare.
2. Read the assigned `name_servers`; do not guess.
3. Copy important DNS records before nameserver cutover when continuity matters.
4. Change registrar nameservers to Cloudflare’s assigned pair.
5. Poll zone status until `active`.
6. Add redirects/mail/web records only when the zone exists; activation is required for public use.

Pending-zone limit behavior: Cloudflare may refuse additional zones until some pending zones activate. Activate the pending domains, then retry adding the rest.

## Tunnel Multiplexing

For one tunnel serving multiple hostnames:

```json
{
  "config": {
    "ingress": [
      { "hostname": "ops.example.com", "service": "http://localhost:8765", "originRequest": {} },
      { "hostname": "kb.example.com", "service": "http://localhost:8766", "originRequest": {} },
      { "hostname": "stat.example.com", "service": "http://localhost:8767", "originRequest": {} },
      { "hostname": "eval.example.com", "service": "http://localhost:8768", "originRequest": {} },
      { "service": "http_status:404" }
    ]
  }
}
```

DNS for each hostname should be a proxied CNAME to:

```text
<tunnel-id>.cfargotunnel.com
```

## Access for MCP Hosts

Create either:

- one self-hosted Access app per hostname, each with the same service-token policy, or
- a wildcard app if the intended protection model is identical for all subdomains.

For non-browser MCP clients, the policy should be:

```json
{
  "decision": "non_identity",
  "include": [{ "service_token": { "token_id": "<service-token-id>" } }]
}
```

Keep service-token values out of logs. If a retry finds an existing token, reuse the stored secret instead of rotating it.

## Proton Mail DNS Handoff

Ask the user to add domains in Proton and provide Proton’s exact DNS values:

- verification TXT
- MX records
- SPF TXT
- DKIM CNAMEs
- DMARC TXT

Common Proton mail pattern can include:

```text
MX @ mail.protonmail.ch priority 10
MX @ mailsec.protonmail.ch priority 20
TXT @ v=spf1 include:_spf.protonmail.ch mx ~all
```

Do not invent verification tokens or DKIM targets; they are domain-specific. Create send/receive addresses in Proton before MX cutover. For receive-only domains, configure explicit addresses or catch-all in Proton.

## Redirects

Use permanent 301 redirects for intentional domain moves. Avoid masked redirects; they iframe the destination and commonly break SEO, auth, analytics, headers, and user expectations.
