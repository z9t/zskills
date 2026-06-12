# Pi Worker — Lightweight Cron-Based Agent Pattern

## When to use

When deploying a Hermes agent to a resource-constrained Raspberry Pi that's already running 15+ Docker containers and has <2GB free RAM. A full Dockerised Hermes agent would be too heavy.

## Architecture

```
Cron (every 15 min) → pi-worker.py → health checks → Pushover alerts
                                    → self-healing (docker restart)
                                    → energy snapshot from InfluxDB
```

No LLM runtime. No agent loop. Just a Python script triggered by cron.

## Deployment Steps

1. **Install on Pi** (via SSH relay through macdaddy):
   ```bash
   scp -i ~/.ssh/minidad_id_ed25519 pi-worker.py timoshaughnessy@192.168.4.45:/tmp/
   ssh macdaddy "scp -i ~/.ssh/pi_sandringham /tmp/pi-worker.py tim@192.168.4.75:~/"
   ```

2. **Set up cron on Pi**:
   ```bash
   (crontab -l 2>/dev/null | grep -v pi-worker.py; echo "*/15 * * * * python3 ~/pi-worker.py >> ~/pi-worker.log 2>&1") | crontab -
   ```

3. **Configure Pushover credentials** in the script.

## Worker Capabilities

- Docker container health checks (auto-restart down containers)
- Disk space alerts (<5GB free)
- Memory alerts (<500MB available)
- Internet connectivity check
- SSH service liveness
- Daily energy snapshot from InfluxDB
- Pushover notifications (silent when healthy, alert on issues)
- Heartbeat every 6 hours

## Pitfalls

- **State.db vs memory**: Pi has limited RAM. Don't run a full agent — it'll OOM with 15 containers already running.
- **Pushover keys**: Must be in the worker script itself, not in .env (cron has minimal env).
- **Silent when healthy**: The worker only sends Pushover on problems. Users don't get spammed.
