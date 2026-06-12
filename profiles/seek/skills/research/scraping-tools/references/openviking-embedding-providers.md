# OpenViking v0.3.17 — Embedding Provider Reference

From debugging a config swap from MiniMax to OpenRouter and back. Key findings:

## Supported embedding providers

From the OpenViking Docker container validation error:

```
Must be one of: 'openai', 'azure', 'volcengine', 'vikingdb', 'jina', 'ollama',
'gemini', 'voyage', 'dashscope', 'minimax', 'cohere', 'litellm', 'local'
```

## openai provider (for OpenRouter / any OpenAI-compatible API)

When using provider: "openai" with a non-OpenAI base URL, the config needs:

```json
{
  "provider": "openai",
  "api_key": "...",
  "model": "nvidia/llama-nemotron-embed-vl-1b-v2:free",
  "api_base": "https://openrouter.ai/api/v1",
  "dimension": 2048
}
```

However — the OpenAI v1 Python client inside the Docker container (version 2.24.0) may construct requests differently than direct API calls. OpenRouter's embedding endpoint requires specific headers that the client may not send (HTTP-Referer). Direct urllib requests work fine; the client may not.

## MiniMax provider

```json
{
  "provider": "minimax",
  "api_key": "...",
  "model": "embo-01",
  "api_base": "https://api.minimax.io/v1/embeddings",
  "dimension": 1536,
  "query_param": "query",
  "document_param": "db"
}
```

MiniMax uses non-standard parameter names (texts instead of input, type instead of the OpenAI format). OpenViking handles this via query_param and document_param fields. Rate-limited on free tier (RPM limit hit easily).

## Config location

On z9t-hub: `/home/z9t-hub/.openviking/ov.conf` (mounted into Docker at `/app/.openviking/ov.conf`)

Docker run:
```
docker run -d --name openviking --restart unless-stopped \
  -v /home/z9t-hub/.openviking:/app/.openviking \
  -e OPENVIKING_CONFIG_FILE=/app/.openviking/ov.conf \
  ghcr.io/volcengine/openviking:latest
```

## Caddy proxy

The OpenViking stack includes a Caddy container that proxies `:1933` → `openviking:8020`. The Caddyfile is inside the Caddy container (not mounted).
