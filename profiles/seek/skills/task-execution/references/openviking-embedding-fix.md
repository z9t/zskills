# OpenViking Embedding — Fixing "No embedding data received"

## Problem
OpenViking using MiniMax embedding model (`embo-01`) hit RPM rate limits.
Switching to OpenRouter + NVIDIA model gave "No embedding data received" errors.

## Root Cause
The OpenAI Python client defaults to `encoding_format: "base64"` when not specified.
The NVIDIA embedding model (`nvidia/llama-nemotron-embed-vl-1b-v2:free`) only supports `encoding_format: "float"`.
OpenRouter passes through but can't convert when the model rejects base64.

## Fix
Patch the OpenAI client library inside the OpenViking container:

```bash
docker exec openviking sed -i 's/encoding_format"\] = "base64/encoding_format"] = "float/' \
  /app/.venv/lib/python3.13/site-packages/openai/resources/embeddings.py
```

## Verification
```bash
# Test from inside container
docker exec openviking python3 -c "
import json
with open('/app/.openviking/ov.conf') as f:
    k = json.load(f)['embedding']['dense']['api_key']
from openai import OpenAI
c = OpenAI(api_key=k, base_url='https://openrouter.ai/api/v1')
r = c.embeddings.create(model='nvidia/llama-nemotron-embed-vl-1b-v2:free', input='test')
print(f'OK: {len(r.data[0].embedding)} dims')
"
```

## Config on z9t-hub
File: `~/.openviking/ov.conf`
- Embedding provider: `openai`
- Base URL: `https://openrouter.ai/api/v1`
- Model: `nvidia/llama-nemotron-embed-vl-1b-v2:free`
- API key: `OPENROUTER_EMBED_ONLY` from seek's .env
- Dimension: 2048

## Additional: Old queue stuck in circuit breaker
After switching models, old queued embedding requests with the old config
get stuck. Clear them:
```bash
docker exec openviking python3 -c "
import sqlite3
db = '/app/data/_system/queue/queue.db'
conn = sqlite3.connect(db)
for t in ['queue_metadata','queue_messages','sqlite_sequence']:
    conn.execute(f'DELETE FROM [{t}]')
conn.commit()
"
docker restart openviking
```

## Old vs new model
- Old: `embo-01` (MiniMax, 1536 dims) — rates limited
- New: `nvidia/llama-nemotron-embed-vl-1b-v2:free` (OpenRouter, 2048 dims) — no rate limits
