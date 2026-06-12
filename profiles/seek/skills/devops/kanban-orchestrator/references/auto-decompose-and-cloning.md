# Auto-Decompose Setup + Profile Cloning Pattern

## The Pattern

When setting up a Kanban orchestrator fleet, the dispatcher can auto-decompose
triage tasks. Drop a task in Triage, and the orchestrator reads profile
descriptions and fans out to the right agent.

## Configuration

```yaml
# config.yaml for the orchestrator profile
kanban:
  dispatch_in_gateway: true
  dispatch_interval_seconds: 60
  orchestrator_profile: zsoop          # your orchestrator profile name
  auto_decompose: true                 # auto-fan out triage tasks
  auto_decompose_per_tick: 3           # max decompositions per dispatcher tick
```

## Profile Descriptions

The auto-decomposer routes tasks to profiles based on their descriptions.
Set them so the LLM knows who does what:

```bash
hermes profile describe zsoop --text "Server-side orchestrator. Routes tasks, monitors Kanban, oversees fleet. Does not implement."
hermes profile describe zscout --text "Recon and maintenance agent. SSH, system health, package updates, proactive fixes."
```

Without descriptions, the decomposer can still route by name but less precisely.

## Profile Cloning — The Right Way

**Correct pattern** (inherits auth from source):
```bash
hermes profile create zscout --clone --clone-from supe
```

This clones config, .env, SOUL.md, skills, AND credential configuration from
the source profile. The new profile inherits the source's `hermes model` auth
setup automatically. No re-authentication needed.

**Wrong pattern** (manual creation — auth doesn't work):
```bash
hermes profile create scout           # blank profile, no auth
scp -r local_profile server:...       # file copy — misses credential state
```

When the source profile was set up via `hermes model` (selecting existing
credentials), those credentials live in the profile's auth state, not just
in config.yaml. Manual file copies miss this state.

## Gateway + Kanban Setup Sequence

```bash
# 1. Create orchestrator profile (clone from working profile)
hermes profile create zsoop --clone --clone-from supe

# 2. Create worker profiles
hermes profile create zscout --clone --clone-from supe

# 3. Set profile descriptions
hermes profile describe zsoop --text "..."
hermes profile describe zscout --text "..."

# 4. Configure Kanban on orchestrator
hermes -p zsoop config set kanban.orchestrator_profile zsoop
hermes -p zsoop config set kanban.auto_decompose true

# 5. Init Kanban board
hermes kanban init

# 6. Start gateway (hosts dispatcher)
hermes gateway start
```

## Verification

```bash
hermes gateway status    # gateway running → dispatcher running
hermes profile list      # all profiles visible
hermes kanban list       # board active
```

## Pitfalls

- **Gateway must be running** for the dispatcher to pick up tasks. Without it,
  `ready` tasks stay forever.
- **Profile names must exist** — the dispatcher silently drops unknown assignees.
- **Linux vs macOS credential handling differs** — cloning on Linux from a profile
  set up via `hermes model` is the reliable path. Manual .env copying is fragile.
- **Gateway dispatcher is the default** — `hermes kanban daemon` is deprecated
  and races with the gateway dispatcher if both run.
