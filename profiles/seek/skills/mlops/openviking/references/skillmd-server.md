# SkillMD MCP Server — Operations

SkillMD is a Python MCP server that serves the skillmd library over HTTP.
It runs on z9t-hub as a systemd service, bound to the Tailscale interface.

## Quick status

```bash
ssh zi "systemctl status skillmd.service"
ssh zi "curl -s http://100.123.250.84:8765/healthz"
# Expected: "ok"
```

## Service details

- **Systemd unit:** `/etc/systemd/system/skillmd.service`
- **Binary:** `/srv/skillmd/.venv/bin/python -m skillmd_server`
- **Library:** `/srv/skillmd/library/` (298 skills as of June 2026)
- **Token file:** `/etc/skillmd/token` (bearer auth for MCP clients)
- **Bind address:** `100.123.250.84:8765` (Tailscale interface)
- **Allowed hosts:** `z9t-hub`, `z9t-hub.tail-scale.ts.net`, `skillmd.a-eyes.dev`, `skillmd.z9t.me`

## Common operations

### Start / stop / restart

```bash
# Start (needs sudo on z9t-hub — plain systemctl returns "Interactive authentication required")
ssh zi "sudo systemctl start skillmd.service"

# Enable for auto-start on boot
ssh zi "sudo systemctl enable skillmd.service"

# Restart
ssh zi "sudo systemctl restart skillmd.service"

# Check status
ssh zi "systemctl status skillmd.service"
```

### Diagnosing "inactive (dead)"

If the service shows `Active: inactive (dead)`:
1. Check if another process is on port 8765: `ssh zi "ss -tlnp | grep 8765"`
2. Check journal: `ssh zi "sudo journalctl -u skillmd.service --no-pager -n 30"`
3. Start it: `ssh zi "sudo systemctl start skillmd.service"`
4. The service was previously `disabled` (wouldn't survive reboot) — ensure `sudo systemctl enable skillmd.service` has been run.

### Verify it's serving

```bash
# Health check (no auth)
curl -s http://skillmd.a-eyes.dev:8765/healthz

# MCP endpoint (needs bearer token + SSE accept)
TOKEN=$(ssh zi "cat /etc/skillmd/token")
curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Authorization: Bearer *** \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"test","version":"0"}}}' \
  http://skillmd.a-eyes.dev:8765/mcp
```

## DNS resolution

DNSdish resolves `skillmd.a-eyes.dev` → `100.123.250.84` via `/etc/hosts`.
See `references/dnsdish-integration.md`.

## Giving someone access

To let someone upload skills:
1. They must be on the **Tailscale** network (to reach `100.123.250.84`)
2. Give them the **bearer token** from `/etc/skillmd/token` on z9t-hub
3. They connect their MCP client to `http://skillmd.a-eyes.dev:8765/mcp`
4. Or if not using DNSdish: `http://100.123.250.84:8765/mcp`

The MCP tools exposed by the server handle skill creation, editing, and deletion.

## Pitfall: sudo required

On z9t-hub, `systemctl` without `sudo` returns:
```
Failed to start skillmd.service: Interactive authentication required.
```
Always use `sudo systemctl` for system-level services on z9t-hub.
