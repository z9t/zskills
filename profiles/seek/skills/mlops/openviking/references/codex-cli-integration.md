# Codex CLI OpenViking Plugin Configuration

## Plugin location

The Codex OpenViking memory plugin is at:
```
/Users/max/.codex/openviking-plugins-local-marketplace/openviking-memory/
```

It's enabled in `/Users/max/.codex/config.toml` via four lifecycle hooks:
- `SessionStart` (source=clear|startup) — commit orphaned prior sessions
- `UserPromptSubmit` — auto-recall relevant memories
- `Stop` — auto-capture conversation turns
- `PreCompact` — commit session for durable memory extraction

## Server reachability

OpenViking runs as two Docker containers on z9t-hub (`openviking` + `openviking-caddy`). Both must be running. The Cloudflare proxy (`https://ov.z9t.me`) may return a different version number than localhost because of caching — this is cosmetic. Verify the actual server with `ssh zi "docker ps --filter name=openviking"`.

If Codex sessions aren't recalling memories, check:
1. Both containers running: `ssh zi "docker ps --filter name=openviking"`
2. `~/.openviking/ovcli.conf` has correct `url`, `api_key`, `account`, `user`, `agent_id`
3. API responds: `curl -sk https://ov.z9t.me/health -H "Authorization: Bearer test-key-123"`
4. Plugin hooks enabled in `~/.codex/config.toml` (check `hooks.state` section)

## CLI config file: `~/.openviking/ovcli.conf`

The plugin resolves connection config in this priority per `scripts/config.mjs`:
1. Environment variables (`OPENVIKING_URL`, `OPENVIKING_API_KEY`, etc.)
2. `~/.openviking/ovcli.conf` — CLI client config
3. `~/.openviking/ov.conf` — server config
4. Built-in default: `http://127.0.0.1:1933`

Example ovcli.conf for a remote OpenViking server:
```json
{
  "url": "https://ov.z9t.me",
  "api_key": "test-key-123",
  "account": "default",
  "user": "default",
  "agent_id": "codex"
}
```

## Critical: root key requires account/user headers

The root API key (`root_api_key` in ov.conf) CANNOT access tenant-scoped APIs directly — requests return 400 with:
```
ROOT requests to tenant-scoped APIs must include X-OpenViking-Account
and X-OpenViking-User headers. Use a user key for regular data access.
```

The Codex plugin scripts (auto-recall.mjs, auto-capture.mjs, etc.) handle this automatically — they pass `X-OpenViking-Account`, `X-OpenViking-User`, and `X-OpenViking-Agent` headers. The config.mjs resolves these from `ovcli.conf` fields `account`, `user`, `agent_id`.

When testing manually with curl, you MUST add:
```
X-OpenViking-Account: default
X-OpenViking-User: default
X-OpenViking-Agent: codex
```

## Hermes HOME override pitfall

When testing the plugin config from within a Hermes session, `homedir()` resolves to the Hermes profile home (`~/.hermes/profiles/<name>/home/`), not the real `~`. The plugin won't find `~/.openviking/ovcli.conf`. Either set `HOME=/Users/max` explicitly, or set `OPENVIKING_URL` directly.

## Useful env vars

| Variable | Effect |
|---|---|
| `OPENVIKING_URL` / `OPENVIKING_BASE_URL` | Override server URL |
| `OPENVIKING_API_KEY` / `OPENVIKING_BEARER_TOKEN` | Override API key |
| `OPENVIKING_ACCOUNT` | Account header value |
| `OPENVIKING_USER` | User header value |
| `OPENVIKING_AGENT_ID` | Agent header value |
| `OPENVIKING_DEBUG=1` | Enable debug logging |
| `OPENVIKING_DEBUG_LOG` | Debug log path (default: `~/.openviking/logs/codex-hooks.log`) |
| `OPENVIKING_RECALL_LIMIT` | Max memories to recall (default 6) |
| `OPENVIKING_AUTO_RECALL=0` | Disable auto-recall |
| `OPENVIKING_AUTO_CAPTURE=0` | Disable auto-capture |
