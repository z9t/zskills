# Firecrawl Self-Hosted — Docker Deployment on Linux Server

Deploy your own Firecrawl instance on a Linux server (e.g. z9t-hub) to
scrape JS-rendered pages without an API key. Wiring it into Hermes MCP.

## Prerequisites

- Linux server with Docker installed (`curl -fsSL https://get.docker.com | sudo sh`)
- SSH access to the server
- 4GB+ RAM, 10GB+ disk (Firecrawl needs Redis, RabbitMQ, Postgres, Playwright)

## Deployment

### 1. Pull the compose file

```bash
ssh z9t-hub "mkdir -p /home/z9t-hub/firecrawl"
curl -sL "https://raw.githubusercontent.com/firecrawl/firecrawl/main/docker-compose.yaml" \
  | ssh z9t-hub "cat > /home/z9t-hub/firecrawl/docker-compose.yaml"
```

### 2. Switch to pre-built images

The compose file defaults to building from source. Edit to use ghcr.io images instead:

```bash
ssh z9t-hub "cd /home/z9t-hub/firecrawl && \
  sed -i 's/^  build: apps\/api$/  # build: apps\/api/' docker-compose.yaml && \
  sed -i 's/^  # image: ghcr.io\/firecrawl\/firecrawl$/  image: ghcr.io\/firecrawl\/firecrawl/' docker-compose.yaml && \
  sed -i 's/^    build: apps\/playwright-service-ts$/    # build: apps\/playwright-service-ts/' docker-compose.yaml && \
  sed -i 's/^    # image: ghcr.io\/firecrawl\/playwright-service:latest$/    image: ghcr.io\/firecrawl\/playwright-service:latest/' docker-compose.yaml && \
  sed -i 's/^    build: apps\/nuq-postgres$/    # build: apps\/nuq-postgres/' docker-compose.yaml && \
  sed -i 's/^    # image: ghcr.io\/firecrawl\/nuq-postgres:latest$/    image: ghcr.io\/firecrawl\/nuq-postgres:latest/' docker-compose.yaml"
```

### 3. Create minimal .env

```bash
ssh z9t-hub "cat > /home/z9t-hub/firecrawl/.env << 'EOF'
REDIS_URL=redis://redis:6379
REDIS_RATE_LIMIT_URL=redis://redis:6379
PLAYWRIGHT_MICROSERVICE_URL=http://playwright-service:3000/scrape
POSTGRES_USER=postgres
POSTGRES_PASSWORD=firecrawl
POSTGRES_DB=firecrawl
POSTGRES_HOST=nuq-postgres
POSTGRES_PORT=5432
USE_DB_AUTHENTICATION=false
NUM_WORKERS_PER_QUEUE=4
BROWSER_POOL_SIZE=2
PORT=3002
OPENAI_API_KEY=
EOF"
```

No OpenAI key needed for basic scraping — only for LLM features (summarisation, extraction).

### 4. Fix RabbitMQ healthcheck

RabbitMQ is slow to boot in Docker. The default healthcheck (5s start_period, 3 retries)
is too aggressive. Relax it:

```bash
ssh z9t-hub "cd /home/z9t-hub/firecrawl && \
  sed -i 's/start_period: 5s/start_period: 30s/' docker-compose.yaml && \
  sed -i 's/retries: 3/retries: 10/' docker-compose.yaml"
```

If RabbitMQ fails with an Erlang cookie permission error, clean up stale containers:

```bash
ssh z9t-hub "sudo docker rm -f \$(sudo docker ps -aq --filter name=firecrawl) 2>/dev/null"
```

### 5. Start

```bash
ssh z9t-hub "cd /home/z9t-hub/firecrawl && sudo docker compose up -d"
```

Wait ~60s for all services to become healthy. Check with:

```bash
ssh z9t-hub "sudo docker ps --filter name=firecrawl"
```

All containers should show `Up` (healthy). The API is at `http://z9t-hub:3002`.

## Wiring into Hermes MCP

Add to `~/.hermes/config.yaml` under `mcp_servers`:

```yaml
mcp_servers:
  firecrawl:
    command: "npx"
    args: ["-y", "firecrawl-mcp"]
    env:
      FIRECRAWL_API_URL: "http://z9t-hub:3002"
      FIRECRAWL_API_KEY: "no-auth-needed"
    timeout: 120
```

Restart the agent. Firecrawl MCP tools will appear as `mcp_firecrawl_*`.

## Using without an API key

The self-hosted instance doesn't require authentication by default
(`USE_DB_AUTHENTICATION=false`). The MCP server still requires a non-empty
`FIRECRAWL_API_KEY` value to initialise — pass any string (e.g. `no-auth-needed`).

## Using from Python

```python
from firecrawl import FirecrawlApp
app = FirecrawlApp(api_key="no-auth-needed", api_url="http://z9t-hub:3002")
result = app.scrape_url("https://example.com", params={"formats": ["markdown"]})
```

## Troubleshooting

- **RabbitMQ unhealthy:** check logs with `sudo docker logs firecrawl-rabbitmq-1`.
  If "cookie: eacces", remove stale containers and restart.
- **API container stuck at "Created":** RabbitMQ hasn't passed its healthcheck yet.
  Wait longer or relax the healthcheck further.
- **404 from API:** the PORT might not match. Check `docker-compose.yaml` for
  the `ports:` mapping.
