# Cron + Profile Gateway Awareness

## Pitfall: Cron jobs don't dispatch without gateways running

When creating cron jobs with `profile: <name>`, the cron scheduler dispatches them through the gateway process. Two things must be running:

1. **The creating profile's gateway** — the cron job is registered in the profile's state DB, and the scheduler runs inside that gateway process.

2. **The target profile's gateway** — the agent session runs under the target profile, which needs its own gateway to spawn a chat session.

Symptom: `hermes cron run <job_id>` schedules the job but `last_run_at` stays null forever. Checking `pidge list` shows new messages still in state `new` — nothing was processed.

Fix:
```bash
# Start your profile's gateway (where cron jobs were created)
hermes gateway start

# Start target profile's gateway
hermes -p <profile> gateway start

# Verify
hermes gateway status
```

## Pidge Root Sandbox

Hermes terminal resolves `~` to the profile home (`~/.hermes/profiles/<name>/home/`), not the macOS user home. The system Pidge root is at `/Users/max/.pidge`. Always pass `PIDGE_ROOT` explicitly:

```bash
PIDGE_ROOT=/Users/max/.pidge pidge list --for agent --json
```

Not:
```bash
pidge list --for agent --json  # resolves ~/.pidge to sandboxed profile home
```
