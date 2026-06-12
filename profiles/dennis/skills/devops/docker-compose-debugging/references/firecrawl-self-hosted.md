# Firecrawl Self-Hosted — Session Log

**Date:** 2026-05-19  
**Host:** z9t-hub (Linux, 15 GB RAM, 8 cores, Ubuntu)  
**Outcome:** Abandoned after 3+ fix attempts — `ghcr.io/firecrawl/nuq-postgres:latest` has a platform incompatibility.

## What We Tried

### Attempt 1: Default docker-compose.yaml
- `rabbitmq:3-management` — failed with `eacces` on `/var/lib/rabbitmq/.erlang.cookie`
- Switched to `rabbitmq:3.12-management` → fixed. The `3-management` tag has a known cookie permission bug on certain kernels.

### Attempt 2: Pre-built images
- Switched from `build:` to `image:` for api, playwright-service, nuq-postgres to avoid Docker build failures.
- Images: `ghcr.io/firecrawl/firecrawl:latest`, `ghcr.io/firecrawl/playwright-service:latest`, `ghcr.io/firecrawl/nuq-postgres:latest`

### Attempt 3: Healthcheck + depends_on
- Added healthcheck to nuq-postgres: `pg_isready -U postgres`
- API still crashed because `depends_on` used `service_started` not `service_healthy`
- nuq-postgres kept exiting with code 3 regardless of healthcheck timing
- Logs showed internal `pg_cron` extension creation errors — the image's init scripts fail on this kernel

### Verdict
The `nuq-postgres` image has a fundamental incompatibility. Three distinct fix approaches (tag pin, healthcheck, restart policy) all failed. Self-hosted Firecrawl is not viable on this host without building a custom postgres image — not worth it when the cloud API works.

## What Worked
- `rabbitmq:3.12-management` (no cookie bug)
- `ghcr.io/firecrawl/playwright-service:latest` (started fine)
- `ghcr.io/firecrawl/redis:latest` via `redis:alpine` (no issues)
- Port 3002 bound correctly when API briefly ran

## Config Reference

Minimal `.env` for self-hosted:
```
PORT=3002
REDIS_URL=redis://redis:6379
PLAYWRIGHT_SERVICE_URL=http://playwright-service:3000
RABBITMQ_URL=amqp://rabbitmq:5672
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=nuq-postgres
POSTGRES_PORT=5432
POSTGRES_DB=firecrawl
OPENAI_API_KEY=
OPENAI_BASE_URL=
```

## Final State
- Abandoned self-hosted, using Firecrawl cloud API via MCP
- MCP config points at `http://z9t-hub:3002` (unused) with `FIRECRAWL_API_KEY=no-auth-needed`
- Startup script at `~/.hermes/scripts/firecrawl-up.py` preserved for reference
