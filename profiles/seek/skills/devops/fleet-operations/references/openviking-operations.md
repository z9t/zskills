# OpenViking Operations on z9t-hub

OpenViking runs as a Docker container on z9t-hub (port 1933) with a Caddy
reverse-proxy sidecar (port 1934). It provides RAG/memory services used by
the fleet.

## Quick Reference

| Item | Value |
|---|---|
| Docker containers | `openviking`, `openviking-caddy` |
| Server port | 1933 (internal), 1934 (via Caddy, localhost) |
| Config file | `/home/z9t-hub/.openviking/ov.conf` (mounted into container) |
| Data directory | `/home/z9t-hub/.openviking/data/` (persistent) |
| Auth mode | `api_key` with `root_api_key: "test-key-123"` |
| Health check | `curl http://127.0.0.1:1933/health` |

## Common Tasks

### Restart OpenViking

```bash
ssh z9t-hub 'docker restart openviking'
```

Wait for healthy: `docker ps --filter name=openviking` should show "(healthy)".
Or poll `/health` until it returns `{"healthy": true}`.

### Check Logs

```bash
ssh z9t-hub 'docker logs openviking --tail 20'
```

### Update Config

Config is at `/home/z9t-hub/.openviking/ov.conf`. It's bind-mounted into the
container, so changes take effect immediately — but the server should be
restarted to pick them up cleanly.

**Always write locally then SCP.** Heredocs with JSON + API keys inside SSH
command strings break spectacularly on escape nesting. (See also:
`fleet-operations` → pitfalls → "SSH heredocs with JSON/YAML config shells are
escape-hell.")

```bash
# Write locally via Python
python3 << 'PYEOF'
import json
config = {
  "server": { "host": "127.0.0.1", "port": 1933, "auth_mode": "api_key", "root_api_key": "test-key-123" },
  "vlm": { "provider": "minimax", "api_key": "...", "model": "MiniMax-M2.7", "api_base": "https://api.minimax.io/anthropic/v1" },
  "embedding": { "dense": { "provider": "minimax", "api_key": "...", "model": "embo-01", "api_base": "https://api.minimax.io/v1/embeddings", "dimension": 1536, "query_param": "query", "document_param": "db" } }
}
with open('/tmp/ov-fixed.conf', 'w') as f:
    json.dump(config, f, indent=2)
PYEOF

# SCP to z9t-hub
scp /tmp/ov-fixed.conf z9t-hub:/home/z9t-hub/.openviking/ov.conf

# Restart
ssh z9t-hub 'docker restart openviking'

# Verify
ssh z9t-hub 'curl -s http://127.0.0.1:1933/health'
```

## Embedding Troubleshooting

### Debug Protocol (use this order)

When embeddings fail, test the API key directly against the provider endpoint
to distinguish between three failure modes:

1. **Auth failure** — wrong/stale key
2. **Rate limiting** — key works, but quota exhausted
3. **Format incompatibility** — client sends wrong parameter names

```python
import urllib.request, json

API_KEY = "..."  # from Hermes .env

for endpoint in ["https://api.minimax.io/v1/embeddings"]:
    # Try OpenAI format
    data = json.dumps({"model": "embo-01", "input": "test query"}).encode()
    req = urllib.request.Request(endpoint, data=data,
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {API_KEY}"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"OK: {r.read().decode()[:200]}")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code}: {body[:200]}")
```

**Reading the response:**
- `"login fail"` / `"API key not valid"` → auth failure (wrong key)
- `"rate limit exceeded"` → auth passes, quota issue (see below)
- `"invalid params"` / `"missing required parameter"` → format issue

### Symptom: "login fail: Please carry the API secret key"

**Cause:** Wrong/stale MiniMax API key in ov.conf.

**Fix:**
1. Get the working MiniMax key from Hermes `.env`: `grep '^MINIMAX_API_KEY=' /Users/max/.hermes/.env`
2. Write locally → SCP → restart
3. Verify: check logs for `rate limit exceeded` instead of `login fail`

### Symptom: "rate limit exceeded(RPM)"

**Meaning:** Auth works. MiniMax's free tier for `embo-01` has a low RPM
(requests-per-minute) limit. A backlog from when the key was wrong floods
the rate limiter on reconnect.

**Mitigations:**
- Wait for the backlog to clear (circuit breaker + exponential backoff)
- Upgrade MiniMax tier for higher RPM
- Switch to a different embedding provider

### Symptom: MiniMax format incompatibility (when testing directly)

MiniMax's embedding API expects `{"texts": ["query"], "type": "query"}`,
not OpenAI's `{"input": "query"}`. However, OpenViking handles this
internally via `query_param`/`document_param` in the config. The format
issue only appears when you test the API key directly with cURL/Python.

**Rule:** When testing manually, use MiniMax format. When diagnosing
OpenViking failures, trust the logs — OpenViking handles the conversion.

### Diagnostic: Google Gemini / OAuth Credential Chain

If considering Google Gemini as an embedding provider:

1. **Check the API keys in .env:**
   - `GEMINI_API_KEY` and `GOOGLE_API_KEY` — test directly against:
     `curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/embedding-001:embedContent?key=$KEY" \
       -H "Content-Type: application/json" \
       -d '{"model":"models/embedding-001","content":{"parts":[{"text":"test"}]}}'`
   - If `"API key not valid"` → key is stale. Must generate a new one at
     [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

2. **OAuth refresh token approach (will NOT work):**
   - VS Code `application_default_credentials.json` has a valid refresh token
   - Exchange yields an access token, but it lacks `generative-language` scope
   - Result: `ACCESS_TOKEN_SCOPE_INSUFFICIENT` on Gemini endpoints
   - These OAuth clients were created for Google Drive / VS Code, not Gemini

3. **Fix:** Only a fresh API key from Google AI Studio works. Neither the
   .env keys nor the OAuth tokens suffice until the user generates a new key.

## Cloudflared Tunnel & Endpoint Gotcha

OpenViking is exposed via cloudflared tunnel on z9t-hub. The Caddy reverse proxy
binds to port 1934 internally, but cloudflared only tunnels HTTPS on port 443.

**WRONG endpoint:** `http://ov.z9t.me:1934` — port 1934 is NOT tunneled. Times out.
**CORRECT endpoint:** `https://ov.z9t.me` — cloudflared handles TLS, routes to Caddy:1934.

When OpenViking clients (Hermes tools, MCP, etc.) can't connect, check the endpoint
before anything else. HTTP on non-standard ports won't reach the backend through
cloudflared.

## Free Tier Model Circuit Breaker

When using OpenRouter `:free` tier models for embeddings:
- Free tier is rate-limited and frequently drops requests
- OpenViking detects repeated failures and trips its **embedding circuit breaker**
- Once tripped, ALL new embedding requests are re-enqueued instead of processed
- The server remains "healthy" but is functionally paralyzed — no semantic search works

**Symptoms:**
- `docker ps` shows `(healthy)` but queries return nothing
- Logs show: `Embedding circuit breaker is open; re-enqueueing messages`
- Logs show: `Failed to generate embedding: Embedding failed: No embedding data received`
- API key works when tested directly (200), but OpenViking keeps failing

**Fix:**
1. Remove `:free` suffix from model name in ov.conf (paid tier with same key)
2. `docker restart openviking` to clear circuit breaker
3. Old queued messages will re-fail on restart — ignore those, new requests work

**After restart:** The tunnel may return 502 briefly while the container starts,
then 404 on root `/` (normal — API server doesn't serve a root page), then the
MCP endpoint should respond properly.

| Provider | Model | api_base | Dim | Rate Limit | Notes |
|---|---|---|---|---|---|
| MiniMax (free) | embo-01 | `https://api.minimax.io/v1/embeddings` | 1536 | Very low | Key in Hermes .env |
| MiniMax (paid) | embo-01 | same | 1536 | Higher | minimax.io |
| Ollama (local) | qwen3-embedding:8b | `http://host:11434/v1/embeddings` | 1024 | Unlim | Apple Silicon only, not z9t-hub Linux |
| Google Gemini | text-embedding-004 | `https://generativelanguage.googleapis.com/v1beta/openai/embeddings?key=KEY` | 768 | Generous free | Needs fresh AI Studio API key |
| OpenRouter (NVIDIA free) | `nvidia/llama-nemotron-embed-vl-1b-v2:free` | `https://openrouter.ai/api/v1` | 2048 | Generous free tier | Works via direct API, but NOT via OpenViking's embedded openai v1 client |

## OpenRouter Embedding (Fixed: Now Working Inside OpenViking)

OpenRouter has at least 8 embedding models available through its
`/api/v1/embeddings` endpoint (OpenAI-compatible). One free one:

- **`nvidia/llama-nemotron-embed-vl-1b-v2:free`** — 2048-dim vectors, free tier

**The fix (applied 2026-05-25):** NVIDIA embedding models do NOT support
`encoding_format: "base64"`, which is the OpenAI Python client's default.
The client sends `encoding_format: "base64"` unless told otherwise, and
NVIDIA returns a 400 error: *"Nvidia embeddings do not support base64
encoding_format. Use float instead, or omit encoding_format."*

**Fix applied in OpenViking container:**
```bash
docker exec openviking sed -i 's/encoding_format"] = "base64/encoding_format"] = "float/' \
  /app/.venv/lib/python3.13/site-packages/openai/resources/embeddings.py
```

This changes the OpenAI client's default from "base64" to "float" so all
embedding calls work with NVIDIA models.

**GOTCHA:** This patch is in the container and will be lost on container
rebuild/image update. A permanent fix would need OpenViking to pass
`encoding_format="float"` explicitly in its embedding calls, or the patched
package to be baked into the Docker image.

**Test the API directly:**
```python
import requests
r = requests.post(
    "https://openrouter.ai/api/v1/embeddings",
    headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
    json={"model": "nvidia/llama-nemotron-embed-vl-1b-v2:free", "input": "test", "encoding_format": "float"}
)
print(r.json()["data"][0]["embedding"][:5])  # [0.0092, 0.0195, 0.0360, ...]
```

**Config in ov.conf:**
```json
"embedding": { "dense": {
    "provider": "openai",
    "api_key": "<OPENROUTER_EMBED_ONLY key from seek .env>",
    "model": "nvidia/llama-nemotron-embed-vl-1b-v2:free",
    "api_base": "https://openrouter.ai/api/v1",
    "dimension": 2048,
    "query_param": "query",
    "document_param": "db"
}}
```

### Dedicated embedding key for cost tracking

The user maintains a separate OpenRouter key for embeddings 
(`OPENROUTER_EMBED_ONLY` in seek's .env) so costs appear separately
on the OpenRouter dashboard. This key is used in ov.conf, NOT in
Hermes .env. See `fleet-operations` pitfalls for the key-separation pattern.
