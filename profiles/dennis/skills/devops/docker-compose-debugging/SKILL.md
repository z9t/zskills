---
name: docker-compose-debugging
description: "Debug Docker Compose services: healthchecks, race conditions, version pinning, and when to cut losses on self-hosted images."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [docker, docker-compose, debugging, self-hosted, devops, troubleshooting]
    related_skills: [systematic-debugging, spike]
---

# Docker Compose Debugging

## Overview

Docker Compose services fail in predictable patterns. Random restarts and blind image swaps waste time. This skill covers the common failure modes, the fix patterns that actually work, and when to stop and declare an image incompatible.

**Core principle:** Multi-service startups are timing problems. Fix the ordering, not the symptoms.

## When to Use

- Docker Compose services crash on startup or exit immediately
- Services show "unhealthy" after coming up
- Multi-service apps fail with connection refused between containers
- Self-hosted OSS images won't start on your kernel/host

## Phase 1: Triage

Gather evidence before touching anything:

```bash
# What's actually running (or dead)?
docker ps -a --format '{{.Names}} {{.Status}}'

# Last burst of logs from the dead container
docker logs <container> --tail 50

# Full compose config (catches env var surprises)
docker compose config | head -80
```

**Read the exit code.** `Exited (1)` vs `Exited (137)` (OOM) vs `Exited (3)` (app-level) tell different stories.

## Phase 2: Common Failure Patterns

### Pattern A: Database Not Ready (ECONNREFUSED)

**Symptom:** App container crashes with `connect ECONNREFUSED <ip>:5432` or similar. Postgres/MySQL container is up but app tried to connect before it was accepting.

**Root cause:** `depends_on` without `condition: service_healthy` only waits for the container process to start, not for the database to accept connections.

**Fix — add healthcheck + wire it as a dependency:**

```yaml
services:
  postgres:
    image: postgres:16
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 3s
      timeout: 3s
      retries: 10
      start_period: 10s   # give it time to init

  api:
    depends_on:
      postgres:
        condition: service_healthy   # not service_started
```

**Pitfall:** Adding `restart: unless-stopped` to the app masks the race condition — it will eventually come up after enough retries, but you've hidden the real fix and startup will be slow every time.

### Pattern B: Permission Denied Inside Container

**Symptom:** Container exits with `eacces` or `permission denied` on a file the image owns internally (not a mounted volume).

**Root cause:** The image expects a specific file permission pattern that the entrypoint script or base image version doesn't produce.

**Fix — pin to an older image tag where the bug doesn't exist:**

```yaml
# Broken on :latest or :3-management
rabbitmq:
  image: rabbitmq:3.12-management   # ← specific older tag
```

Do NOT try to fix this with `chmod` in a custom entrypoint or volume mount. The image is broken for your platform — pin and move on.

### Pattern C: Image Won't Start (Kernel/Platform Incompatibility)

**Symptom:** Container exits immediately with obscure error (exit code 3, segfault, or silent crash). Works on some machines, not yours. Logs show errors from deep inside the app's own init scripts.

**Root cause:** The image was built for a different kernel version, libc, or architecture than your host.

**Fix options (in order):**
1. Try an older image tag (often resolves it — newer tags sometimes break compatibility)
2. Check the project's GitHub issues for your kernel version
3. If nothing after 2-3 attempts → **declare the image incompatible and move on.** Do not spend hours debugging someone else's Docker image.

### Pattern D: Port Already Bound

**Symptom:** `bind: address already in use` on the host port.

**Fix:**
```bash
# Find what's on the port
sudo lsof -i :3002
# Kill it or change the compose port mapping
```

## Phase 3: The Startup Script Pattern

For multi-service apps that need ordered startup with verification, write a thin helper script rather than manually repeating commands:

```python
#!/usr/bin/env python3
"""firecrawl-up.py — cleanup, start, wait for health, report."""
import subprocess, time

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

# 1. Clean slate
run("docker compose -f /path/to/compose.yaml down --remove-orphans")

# 2. Start
run("docker compose -f /path/to/compose.yaml up -d")

# 3. Wait + poll
for _ in range(12):  # 60s total
    time.sleep(5)
    r = run("docker ps --format '{{.Names}} {{.Status}}'")
    print(r.stdout)
    if all(svc in r.stdout and 'Up' in r.stdout for svc in EXPECTED):
        print("All healthy")
        break
```

Keep this script in the project, not in shared utilities — it's project-specific.

## Phase 4: When to Cut Losses

**Stop after 3 failed fix attempts on a self-hosted image.** The rule of three from `systematic-debugging` applies here too: if you've tried 3 different approaches (tag pin, healthcheck wiring, restart policy) and the container still won't stay up, the image likely has a fundamental incompatibility with your host.

Signs you should walk away:
- The image's own init scripts are erroring (not your config)
- GitHub issues show the same error unresolved for months
- The project's Docker setup is clearly a secondary concern (primary is k8s/cloud)
- You're reading the image's entrypoint.sh to debug it

**A working cloud API is better than a broken self-hosted instance.** Don't let sunk cost keep you debugging.

## Quick Reference

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| ECONNREFUSED to db | Race condition | healthcheck + depends_on: service_healthy |
| eacces on internal file | Image version bug | Pin older tag (e.g., rabbitmq:3.12-management) |
| Container exits immediately, obscure error | Platform incompatibility | Try older tag → check issues → cut losses |
| Port already in use | Host port conflict | lsof + kill or remap port |
| Services start but unhealthy | Missing healthcheck | Add pg_isready / curl healthcheck |

## References

- `references/firecrawl-self-hosted.md` — Session log: Firecrawl self-hosted on Ubuntu, specific image tags that worked/failed, exact error transcripts.
