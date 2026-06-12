# OpenViking Embedding Debug Session

Real-world example of API service debugging with multiple provider options.

## The Problem

OpenViking's embedding provider (MiniMax embo-01) was failing. The log showed "login fail" — wrong API key in the Docker container's ov.conf.

## Debugging Trail

### Phase 1: Check the Error
```
MiniMax embedding failed: MiniMax API error: login fail
```
Immediately clear: auth issue, not a network or model issue.

### Phase 2: Find the Config
- OpenViking runs in Docker on z9t-hub
- Config at `/home/z9t-hub/.openviking/ov.conf` mounted into container
- Volume bind: `docker inspect openviking → HostConfig.Binds`
- The ov.conf had an old API key

### Phase 3: Fix the Key
- Copied the working `MINIMAX_API_KEY` from Hermes .env into ov.conf
- Restarted container: `docker restart openviking`
- New error: `rate limit exceeded(RPM)` — auth WORKS now!

### Phase 4: Investigate Alternatives
- MiniMax free tier has aggressive RPM limits
- Backlog from when key was broken keeps hitting the limit

### Phase 5: Evaluate Alternative Embedding Providers

| Provider | Format | Status | Notes |
|----------|--------|--------|-------|
| MiniMax embo-01 | Non-OpenAI (`texts`+`type` params) | Working but rate-limited | OpenViking knows MiniMax format via `query_param`/`document_param` |
| OpenRouter | OpenAI-compatible | Works via direct API call | Free NVIDIA model: `llama-nemotron-embed-vl-1b-v2:free`, 2048 dim |
| Google Gemini | OpenAI-compatible via v1beta | API keys invalid | Keys in .env expired |
| Ollama local | OpenAI-compatible | Not available on z9t-hub | Would need install, GPU RAM concerns |

### Phase 6: OpenRouter Integration Attempt
- OpenViking supports providers: `openai`, `azure`, `minimax`, `gemini`, `ollama`, etc.
- Tried `provider: openai` with `api_base: https://openrouter.ai/api/v1`
- OpenRouter needs `HTTP-Referer` header — OpenViking's Python OpenAI client doesn't send it
- Tried setting `HTTP_REFERER` env var on container — OpenAI Python v1 client doesn't read it
- Reverted to MiniMax (key correct, will work after rate limit backlog clears)

### Phase 7: OpenRouter Embedding Model Discovery

The model `nvidia/llama-nemotron-embed-vl-1b-v2:free` was found by the user telling me directly.

**Lesson: Searching OpenRouter's model list**
- The `/api/v1/models` endpoint returns chat/completion models
- Embedding models are NOT listed in this endpoint — they're only usable via `/api/v1/embeddings`
- Searching for "embed" in model IDs won't find them because they're not in the model list
- You must check the OpenRouter website or ask the user

## Key Takeaways

### API Investigation Rules

1. **Check the endpoint, not just the listing.** Embedding models may work via a dedicated `/v1/embeddings` endpoint without appearing in `/v1/models`.
2. **Test the API directly.** Before debugging integration issues, verify the raw API call works: `curl -X POST <url> -H "Authorization: Bearer <key>" -d '...'`.
3. **Check provider-specific requirements.** OpenRouter needs `HTTP-Referer` or `X-Title` header. Most other providers don't.
4. **Version matters.** The OpenAI v0 client (`openai.Embedding.create()`) uses different API from v1 (`client.embeddings.create()`). OpenViking's container had v1 (2.24.0).
5. **Rate limits indicate auth works.** "rate limit exceeded" means the key is accepted — you just need to wait or upgrade.

### OpenViking-Specific Config

```json
{
  "embedding": {
    "dense": {
      "provider": "minimax",       // Valid: openai, minimax, gemini, ollama, etc.
      "api_key": "sk-...",
      "model": "embo-01",
      "api_base": "https://api.minimax.io/v1/embeddings",
      "dimension": 1536,
      "query_param": "query",       // MiniMax-specific parameter mapping
      "document_param": "db"
    }
  }
}
```

## NVIDIA OpenRouter Embedding Fix

When switching from MiniMax to OpenRouter NVIDIA models:

1. **Encoding format:** NVIDIA models return `encoding_format: "float"`, not `"base64"`. The OpenAI Python client defaults to `"base64"`. Patch `/app/.venv/lib/python3.13/site-packages/openai/resources/embeddings.py`: change `params["encoding_format"] = "base64"` to `params["encoding_format"] = "float"`.

2. **Circuit breaker persistence:** The embedding circuit breaker state is stored in `/app/data/_system/queue/queue.db`, NOT in memory. Docker restart doesn't clear it. Clear stuck queue with:
```python
import sqlite3
db = "/app/data/_system/queue/queue.db"
conn = sqlite3.connect(db)
cur = conn.cursor()
for t in ["queue_metadata", "queue_messages", "sqlite_sequence"]:
    cur.execute(f"DELETE FROM [{t}]")
conn.commit()
conn.close()
```
Then restart: `docker restart openviking`

3. **Schema mismatch:** After switching models, the existing collection metadata still references the old model (e.g. embo-01, 1536 dims vs NVIDIA, 2048 dims). OpenViking warns but continues — old embeddings remain usable but new ones use the current config.

**Supported embedding providers:** openai, azure, volcengine, vikingdb, jina, ollama, gemini, voyage, dashscope, minimax, cohere, litellm, local

### Testing OpenRouter Embeddings

```python
import urllib.request, json

req = urllib.request.Request(
    'https://openrouter.ai/api/v1/embeddings',
    data=json.dumps({
        "model": "nvidia/llama-nemotron-embed-vl-1b-v2:free",
        "input": "test query"
    }).encode(),
    headers={
        'Content-Type': 'application/json',
        'Authorization': 'Bearer sk-or-...',
        'HTTP-Referer': 'https://your-app.local'    # REQUIRED by OpenRouter
    }
)
with urllib.request.urlopen(req, timeout=20) as resp:
    result = json.loads(resp.read())
    dims = len(result['data'][0]['embedding'])
    print(f"2048-dim vector: {dims}")
```
