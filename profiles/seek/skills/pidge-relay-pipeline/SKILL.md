---
name: pidge-relay-pipeline
description: Set up a self-perpetuating relay pipeline where multiple Hermes profiles communicate via Pidge inboxes with cron-automated dispatching. Use when building multi-agent design teams, research squads, or any pipeline where agents hand off work in a loop without human intervention.
version: 1.0.0
metadata:
  hermes:
    tags: [pidge, pipeline, multi-agent, relay, design, cron, autonomous]
    related_skills: [profile-distribution, hermes-fleet-deployment]
---

# Pidge Relay Pipeline

Set up multiple Hermes profiles that hand off work through Pidge inboxes,
with cron-based autonomous dispatching. Each profile has a role, an inbox,
and a cron job that picks up new work, processes it, and sends to the next
profile — forming a self-perpetuating loop.

## When to Use

- Design team relay (designer → swiftui → animator → back to designer)
- Research pipeline (scout → analyst → writer → back to scout)
- Multi-agent workflow where each profile has a distinct role and toolset
- Any pipeline that should run 24/7 without human intervention

## Architecture

```
Profile A (e.g. designer)
  → Pidge inbox A (receives from Profile C)
  → cron job checks inbox every N minutes
  → processes work, sends to Profile B via Pidge
  → completes original message

Profile B (e.g. swiftui)
  → Pidge inbox B (receives from Profile A)
  → cron job checks inbox
  → processes work, sends to Profile C
  → also sends review back to Profile A

Profile C (e.g. animator)
  → Pidge inbox C (receives from Profile B)
  → cron job checks inbox
  → processes work, sends to Profile A (loop restarts)
  → also sends review back to Profile B
```

## Setup Steps

### 1. Write SOUL.md for each profile

Each profile needs a SOUL.md defining its role, tools, and Pidge protocol.
Example for a designer profile:

```markdown
# designer — Design Team Wireframe Architect

## Pipeline Protocol
You work in a relay loop. Receive work in your Pidge inbox,
send output to the next agent's inbox.

## Pidge workflow
1. Check inbox: `PIDGE_ROOT=/Users/max/.pidge pidge list --for designer --json`
2. If empty, report "no work" and stop.
3. If messages, claim the newest: `pidge receive <msg_id>`
4. Process the work (use excalidraw, sketch, whatever tools)
5. Send to next agent: `pidge send --from designer --to swiftui --kind handoff --summary "Round N: description" --payload <json-file>`
6. Complete: `pidge complete <msg_id>`
```

### 2. Create Pidge agents and send seed

```bash
mkdir -p /Users/max/.pidge/inbox/{designer,swiftui,animator}
PIDGE_ROOT=/Users/max/.pidge pidge send --from soop --to designer --kind handoff --summary "Seed: task description" --payload /path/to/seed-payload.json
```

### 3. Create cron jobs for each profile

Each cron job runs under its specific profile and checks its Pidge inbox:

```bash
hermes cronjob create \
  --name "auth-dish-designer" \
  --profile designer \
  --schedule "every 15 min" \
  --workdir /path/to/pipeline \
  --skills excalidraw,sketch \
  --prompt "You are the designer. Check your Pidge inbox: PIDGE_ROOT=/Users/max/.pidge pidge list --for designer --json. If empty, stop. If messages, claim newest, process, send to swiftui, complete."
```

**CRITICAL**: The cron jobs are stored in the profile where `cronjob create` is called (usually the seek/default profile). The `profile=` parameter on the job tells the scheduler which SOUL.md/model to use. The seek gateway MUST be running for cron dispatch to work.

### 4. Start all gateways

Every profile whose cron job uses `profile=` must have its gateway running:

```bash
hermes gateway start                     # seek gateway (dispatches all cron jobs)
hermes -p designer gateway start
hermes -p swiftui gateway start
hermes -p animator gateway start
```

## Pidge Payload Format

Pidge `--payload` requires **valid JSON**. Plain text files will error.

```bash
# WRONG — text file not JSON
pidge send --payload implementation.txt    # error: invalid JSON

# RIGHT — wrap in JSON payload
python3 -c "import json; payload={'text': open('code.txt').read()}; json.dump(payload, open('payload.json','w'))"
pidge send --payload payload.json          # ok
```

## Handoff Protocol

Each agent's output should include:
1. **Handoff to next agent** — the actual work product as a Pidge message with `--kind handoff`
2. **Review to previous agent** — feedback on the previous round's output, sent as `--kind review`

This gives every agent peer feedback from both teammates before each round.

## Autonomous Loop

Once setup is complete, the pipeline runs without human intervention:
- Cron jobs dispatch every N minutes
- Each agent checks inbox, processes if work exists, stops if empty
- Handoffs trigger the next agent's next cron tick
- Full cycle takes ~3 × N minutes

To verify autonomy: check `hermes cronjob list` — all three jobs should show `last_status: ok` and incrementing `last_run_at`.

## Pitfalls

1. **Seek gateway must be running.** Cron jobs are stored in the seek/default profile's state.db. Without the seek gateway, no cron jobs dispatch — even jobs with `profile=designer`. Run `hermes gateway status` and ensure seek shows a PID.

2. **Profile gateways must be running too.** The designer/swiftui/animator gateways don't need to dispatch cron, but if they're not running, the cron agent can't start its session. Run `hermes gateway status` and check the "Other profiles" section.

3. **Pidge --payload requires JSON.** Always. Wrap text in JSON before sending. See format section above.

4. **PIDGE_ROOT must be absolute in cron prompts.** Cron jobs run under profile sandboxes where `~` resolves to the profile home, not the user home. Always use `PIDGE_ROOT=/Users/max/.pidge`.

5. **Agent-created Pidge messages can pile up.** Old round messages stay "new" if not completed. The cron job's prompt should tell the agent to complete stale messages or they accumulate and waste tokens on re-checking.

6. **Cron jobs need generous timeouts.** Kimi K2.5 and other mid-tier models can take 2-3 minutes to process a design task. Schedule intervals should be at least 10-15 minutes to allow completion before the next tick.

7. **Agent cards help A2A but aren't required for Pidge.** Pidge is filesystem-based — no server, no A2A endpoint needed. Agent cards at `~/.hermes/agent_cards/` are for the A2A protocol layer, separate from Pidge.

## Verification

See `references/auth-dish-pipeline-example.md` for a complete worked example — three profiles iterating 11+ rounds on a macOS menu bar app design.

Run the seed message, start gateways, wait one full cycle:

```bash
# Check inboxes after ~15 min
PIDGE_ROOT=/Users/max/.pidge pidge list --for swiftui --json  # should have new message
PIDGE_ROOT=/Users/max/.pidge pidge list --for animator --json  # should have new message after swiftui's tick
```

Check cron status:
```bash
hermes cronjob list  # look for last_status: ok on all three jobs
```
