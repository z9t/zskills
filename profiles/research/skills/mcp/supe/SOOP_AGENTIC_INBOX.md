# SOOP Agentic Inbox

Status: 2026-05-04 AEST.

## Current Domains

- Primary SOOP email namespace: `soop.work`
- Existing working fallback namespace: `z9t.me`
- Agentic Inbox MCP endpoint still working today: `https://m.z9t.me/mcp`
- `m.soop.work` is not yet a working MCP endpoint; do not switch commands to it until Cloudflare Access and Worker routing are configured and tested.

## Nameservers

`soop.work` is in Cloudflare with assigned nameservers:

- `alan.ns.cloudflare.com`
- `aria.ns.cloudflare.com`

At the registrar, change from Namecheap BasicDNS (`dns1.registrar-servers.com`, `dns2.registrar-servers.com`) to the two Cloudflare nameservers above.

## SOOP Mailboxes

Created in Agentic Inbox storage:

- `doop@soop.work` - top manager / global coordinator
- `tasks@soop.work` - shared task intake
- `dev@soop.work` - development supervisor
- `ops@soop.work` - operations supervisor
- `design@soop.work` - design supervisor
- `intel@soop.work` - research / source-backed briefs
- `rend@soop.work` - REND worker/device
- `m2@soop.work` - M2 worker/device
- `hub@soop.work` - Z hub worker/device
- `mm@soop.work` - Mac mini worker/device

Existing `z9t.me` mailboxes remain valid fallback addresses:

- `hub@z9t.me`
- `m2@z9t.me`
- `mm@z9t.me`
- `rend@z9t.me`
- `tasks@z9t.me`

## Operational Rule

Use `soop.work` names in new human-facing SOOP references. Keep `z9t.me` as fallback until external mail delivery to `soop.work` is verified.

Shared and department inboxes are intake channels, not atomic work queues. A worker must claim or coordinate through Supe/supervisor state before starting work from:

- `tasks@soop.work`
- `dev@soop.work`
- `ops@soop.work`
- `design@soop.work`
- `intel@soop.work`

If direct SSH/A2A fails, send a concise receipt/update by Agentic Inbox.

## Known Blocker

Cloudflare DNS records for `soop.work` mail have been created in the pending zone, but the current API token returns `403 Authentication error` when creating Email Routing rules for the new zone. Retry after the nameserver switch activates the zone; if it still returns `403`, the token needs Email Routing edit scope for `soop.work`.
