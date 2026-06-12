---
name: openviking
description: "Operate OpenViking context database on z9t-hub — Docker management, embedding model config, queue maintenance, circuit breaker recovery. Use when OpenViking embeddings fail, the circuit breaker is stuck open, or a model needs switching."
---

# OpenViking

## Where it runs
Two Docker containers on z9t-hub: `openviking` (app, port 1933 internal) and `openviking-caddy` (reverse proxy, port 1934 host-facing).
Accessible via `http://10.0.0.17:1934` from this Mac, `https://ov.z9t.me` (Cloudflare proxy, preferred for Codex), or `http://openviking:1933` from within the Docker network.

Both containers must be started together:
```bash
ssh zi "docker start openviking-caddy openviking"
# Wait for healthy: docker ps --filter name=openviking --format '{{.Status}}'
```

If containers have been down for days (e.g. host reboot), they'll likely be in `Exited` state. Use `docker start` (not `docker restart` — that only works on running containers).

## Embedding model config
Config file: `~/.openviking/ov.conf` ([JSON format)

The embedding section has `dense` sub-config with `provider`, `model`, `api_key`, and `api_base`.

### Switching models
1. Update `model`, `provider`, and `api_base` in `ov.conf`
2. Clear the embedding queue (see below)
3. Restart: `docker restart openviking`
4. The dimension change warning is expected — old embeddings stay in their original format

#### Known working embedding config (OpenRouter + NVIDIA)
```json
"dense": {
    "provider": "openai",
    "model": "nvidia/llama-nemotron-embed-vl-1b-v2:free",
    "api_key": "...",
    "api_base": "https://openrouter.ai/api/v1"
}
```

### Embedding format fix (critical for NVIDIA models)
The OpenAI Python client defaults to `encoding_format: "base64"`. NVIDIA models only support `"float"`.

**Patch inside the container (sed targets the assignment, not the type annotation):**
```bash
docker exec openviking sed -i 's/encoding_format"\] = "base64/encoding_format"\] = "float/' /app/.venv/lib/python3.13/site-packages/openai/resources/embeddings.py
docker restart openviking
```

Without the prefix, `sed 's/"base64"/"float"/'` also hits the type annotation line
(`Literal["float", "base64"]`) and corrupts it to `Literal["float", "float"]`.
The specific prefix ensures only the default-assignment line is changed.

### Dimension mismatch on model switch
When switching from MiniMax embo-01 (1536 dims) to NVIDIA nemotron (2048 dims):
- Old embeddings stay in their original format
- New embeddings use the new model's dimension
- OpenViking logs a warning: "Existing collection embedding metadata does not match current configuration"
- This is expected and safe — search quality may degrade for cross-model queries but the system continues working

## Queue maintenance
When the circuit breaker is stuck open (old failed requests blocking new ones):

1. Check queue: `docker exec openviking ls -la /app/data/_system/queue/queue.db`
2. Clear queue:
```bash
docker exec openviking python3 -c "
import sqlite3
db = '/app/data/_system/queue/queue.db'
conn = sqlite3.connect(db)
for t in ['queue_metadata','queue_messages','sqlite_sequence']:
    conn.execute(f'DELETE FROM [{t}]')
conn.commit()
conn.close()
print('Queue cleared')
"
```
3. Restart: `docker restart openviking`
4. Verify: `docker logs --since 30s openviking` should show no circuit breaker errors

## Circuit breaker
- Reset timeout: 300 seconds (5 minutes)
- If persistently open, clear the queue (above) and restart
- The breaker stores state in memory, so restart resets it — but queued messages will re-trigger it if they still fail
- Always clear the queue when changing models

## Codex CLI integration

The Codex OpenViking memory plugin auto-captures and recalls conversation context across sessions. Configuration details in `references/codex-cli-integration.md`.

Key footguns:
- Root API key requires `X-OpenViking-Account` + `X-OpenViking-User` headers
- `ovcli.conf` at `~/.openviking/ovcli.conf` must have `url`, `api_key`, `account`, `user`, `agent_id` fields
- Within Hermes, `homedir()` resolves to profile home — use absolute path or `HOME=/Users/max`

## API key types and header requirements

OpenViking uses two tiers of API keys:

**Root API key** (`root_api_key` in ov.conf): Full admin access. MUST include
`X-OpenViking-Account` and `X-OpenViking-User` headers for tenant-scoped API
calls (search, sessions, content). Without these headers, root-authenticated
requests to `/api/v1/search/search` etc. return 400:
`"ROOT requests to tenant-scoped APIs must include X-OpenViking-Account and X-OpenViking-User headers"`.

**User API keys**: Scoped to a specific account/user. These do NOT require the
extra headers — the key itself carries the tenant context. Prefer user keys
for agent integrations (Codex, Hermes plugins). Generate them via the admin
API or console.

When configuring the Codex openviking-memory plugin (`~/.openviking/ovcli.conf`),
include `account` and `user` fields so the hook scripts can send the headers:

```json
{
  "url": "https://ov.z9t.me",
  "api_key": "test-key-123",
  "account": "default",
  "user": "default",
  "agent_id": "codex"
}
```

The plugin's `config.mjs` resolves these and the hook scripts
(`auto-recall.mjs`, `auto-capture.mjs`, `pre-compact-capture.mjs`) send them
as `X-OpenViking-Account`, `X-OpenViking-User`, and `X-OpenViking-Agent`
headers on every request. Without the account/user in ovcli.conf, root-key
authenticated hooks silently fail.

## When "OpenViking server not connected" — diagnostic flow

This is the #1 failure mode. The Hermes plugin does a health check on init — if it fails, the plugin silently disables itself (`_client = None`). The fix is almost always one of two things:

### Quick diagnostic
```bash
# 1. Are the containers up?
ssh zi "docker ps --filter name=openviking --format '{{.Names}} {{.Status}}'"
# Expected: openviking Up X hours (healthy) + openviking-caddy Up X hours

# 2. Is the health endpoint reachable?
curl -s --max-time 5 http://100.123.250.84:1934/health
# Expected: {"status":"ok","healthy":true,...}

# 3. Does ov.z9t.me resolve? (Cloudflare proxy — needs tunnel)
dig +short ov.z9t.me
# If it returns 104.21.x.x / 172.67.x.x (Cloudflare IPs) and curl fails,
# the Cloudflare tunnel is down — Cloudflare can't reach the origin.
```

### Fix A: Tunnel is down (ov.z9t.me resolves but doesn't connect)
Cloudflare DNS points ov.z9t.me to Cloudflare's edge, but there's no `cloudflared` tunnel connecting Cloudflare to z9t-hub. Three options:

1. **DNSdish (preferred for local dev):** Add `ov.z9t.me → 100.123.250.84` to the DNSdish config at `~/Library/Application Support/dnsdish/config.json` and run `dnsdish-apply-local-mac`. This adds a `/etc/hosts` entry so `ov.z9t.me` resolves locally without any tunnel. See `references/dnsdish-integration.md`.
2. **Direct IP (quick fix):** Change `OPENVIKING_ENDPOINT` in `.env` to `http://100.123.250.84:1934` (direct Tailscale IP). Needs session restart (`/reset` or new session).
3. **Cloudflare tunnel (permanent remote fix):** Install cloudflared and create a tunnel (see "Cloudflare tunnel setup" below).

### Fix B: Containers are down
```bash
ssh zi "docker start openviking-caddy openviking"
# NOT docker restart — that only works on running containers
```

### Fix C: API key invalid
If health check passes but search returns "Invalid API Key", check:
- Root API key must include `X-OpenViking-Account: default` and `X-OpenViking-User: default` headers
- The `.env` key should match `root_api_key` in ov.conf (on z9t-hub: `docker exec openviking cat /app/.openviking/ov.conf`)

## Health check
- Container: `docker ps | grep openviking` — should show "(healthy)"
- Ports: `docker port openviking 1933`
- Logs: `docker logs openviking | grep -i "embed\|error\|circuit\|fail"`
- Test health (through Caddy, port 1934): `curl -s http://100.123.250.84:1934/health`
- Test embedding: 
```bash
docker exec openviking python3 -c "
from openai import OpenAI; import json
k = json.load(open('/app/.openviking/ov.conf'))['embedding']['dense']['api_key']
c = OpenAI(api_key=k, base_url='https://openrouter.ai/api/v1')
r = c.embeddings.create(model='nvidia/llama-nemotron-embed-vl-1b-v2:free', input='test')
print(f'OK: {len(r.data[0].embedding)} dims')
"
```

### Containers exiting silently

OpenViking containers can exit without notice (no crash, just `Exited (143)`). The Caddy container (`openviking-caddy`) exits alongside it. Both must be running for any client to connect. Check: `ssh zi "docker ps -a --filter name=openviking --format '{{.Names}} {{.Status}}'"`. If they show `Exited`, restart with:

```bash
ssh zi "docker start openviking-caddy openviking"
```

## Cloudflare tunnel setup (for ov.z9t.me)

The `ov.z9t.me` domain is Cloudflare-proxied — DNS points to Cloudflare edge IPs. Without a tunnel running on z9t-hub, Cloudflare can't reach the origin (Caddy on port 1934), and all requests to ov.z9t.me time out. This is the root cause when `OPENVIKING_ENDPOINT=https://ov.z9t.me` fails but the direct Tailscale IP works.

### Install cloudflared
```bash
ssh zi "curl -sL https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -o /tmp/cloudflared && sudo mv /tmp/cloudflared /usr/local/bin/cloudflared && sudo chmod +x /usr/local/bin/cloudflared"
```

### Create tunnel (requires Cloudflare dashboard access)
1. `cloudflared tunnel login` (opens browser — needs Cloudflare account)
2. `cloudflared tunnel create ov-tunnel`
3. Configure `/etc/cloudflared/config.yml`:
   ```yaml
   tunnel: <tunnel-id>
   credentials-file: /home/z9t-hub/.cloudflared/<tunnel-id>.json
   ingress:
     - hostname: ov.z9t.me
       service: http://localhost:1934
     - hostname: skillmd.z9t.me
       service: http://localhost:8765
     - service: http_status:404
   ```
4. Install as systemd service: `cloudflared service install`
5. Verify: `curl -s https://ov.z9t.me/health`

### Pitfall: sudo required for systemctl on z9t-hub
`systemctl start skillmd.service` without `sudo` returns "Interactive authentication required." Always use `sudo systemctl` on z9t-hub for system-level services (not `systemctl --user`).

## Codex CLI integration

For configuring Codex CLI to use OpenViking as external memory (plugin, hooks, ovcli.conf, root-key header requirements, Hermes HOME pitfall), see `references/codex-cli-integration.md`.

## Related references

- `references/dnsdish-integration.md` — DNSdish local DNS resolution for z9t-hub services (avoiding Cloudflare tunnel dependency)
- `references/skillmd-server.md` — SkillMD MCP server operations (start/enable/diagnose on z9t-hub, access control)
- `references/codex-cli-integration.md` — Codex CLI OpenViking memory plugin setup
