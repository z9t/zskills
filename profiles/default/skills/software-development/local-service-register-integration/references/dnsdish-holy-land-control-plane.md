# DNSdish Holy-Land Control Plane Notes

Session learning from DNSdish repo review and planning: when a local service register grows into a domain/hosting/mail control plane, do not treat localhost discovery, public DNS, VPS inventory, and mail posture as separate products. Model them as one inventory graph with sanitized cloud snapshots.

## Verified baseline pattern

For DNSdish-class projects, inspect all lanes before planning:

- macOS app: `swift build`, `swift test`
- Cloudflare Worker/state hub: `npm test`, `npm run typecheck`, `npm run build` or dry-run deploy
- Linux/VPS agent: `go test -count=1 ./...`, cross-build target binary
- repo safety: preflight gate, dirty tree, secret grep/redaction checks

A dirty tree is not a blocker to planning, but it is the first implementation risk. Recommend checkpointing/committing before widening scope.

## Target model

Use one inventory layer, not parallel UI tabs that cannot explain each other.

Core entities:

- `DeviceNode`: local Mac, VPS, Linux host, other machines
- `ServiceNode`: listener/process/container/systemd service
- `DomainNode`: registered domain/apex
- `ZoneNode`: DNS zone and serving provider
- `DNSRecordNode`: A/AAAA/CNAME/TXT/MX/NS/etc.
- `HostingNode`: VPS instance, reserved IP, app/platform deployment
- `MailNode`: MX provider, SPF, DKIM selectors, DMARC policy/routing state
- `ExposureEdge`: localhost/LAN/Tailscale/Tunnel/Public relationships
- `OwnershipEdge`: registrar -> domain -> nameservers -> DNS provider -> record -> host/service
- `HealthSnapshot`: DNS, HTTP, TLS, service, mail, provider API status
- `AuditEvent`: hosts write, DNS mutation, registrar mutation, tunnel change, kill attempt

## Cloud state hub rule

The Worker/cloud register should store sanitized snapshots and event summaries only. Do not put registrar, DNS, hosting, mail, or tunnel provider credentials in the Worker by default. Provider clients stay local on the Mac or on a trusted/whitelisted host; credentials live in Keychain or root-only env files.

Useful Worker routes for this class:

- `GET /v1/inventory`
- `POST /v1/inventory/snapshots/{source}`
- `GET /v1/inventory/domains/{domain}`
- `GET /v1/events?limit=N`

KV is acceptable first for latest snapshots; move to D1 only when query/history needs justify it.

## Phasing that worked

1. Stabilize and checkpoint the dirty implementation.
2. Build local inventory graph/models first.
3. Add Worker snapshot push/pull.
4. Add Linux/VPS snapshot push.
5. Verify live DNS writes and nameserver truth.
6. Map hosting/VPS IPs to domains/services.
7. Add mail posture after the domain/hosting graph exists.
8. Add safe registrar writes last, with typed confirmation and public propagation verification.

## Mail posture guardrail

Mail is mostly DNS posture until provider APIs are wired. Inspect MX/SPF/DMARC and only detect DKIM selectors that actually exist. Never invent provider-specific DKIM records; Proton/Google/Fastmail DKIM values must come from the provider UI/API or user-supplied exact values before generating DNSChangePlans.
