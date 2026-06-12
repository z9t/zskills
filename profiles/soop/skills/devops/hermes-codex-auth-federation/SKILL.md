---
name: hermes-codex-auth-federation
description: Use when a Hermes machine has one authenticated Codex profile and many stale profile-local Codex auth shadows. Federate OpenAI Codex auth safely by promoting a validated source profile to the global auth store and clearing per-profile openai-codex shadows.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [hermes, auth, codex, profiles, devops]
    related_skills: [hermes-agent, hermes-operations, remote-system-access]
---

# Hermes Codex Auth Federation

## Overview

Use this when Max has authenticated one Hermes profile on a machine, but other profiles keep asking for a fresh OpenAI Codex device code.

Hermes profile auth is intentionally isolated, but named profiles can fall back to the machine-global auth store at `~/.hermes/auth.json` when they do not have their own local provider entry. The stable pattern is therefore:

1. Authenticate one source profile on that machine, e.g. `soop` locally or `zsoop`/`noel-knowall` on z9t-hub.
2. Promote that source profile's `openai-codex` state/pool into global `~/.hermes/auth.json`.
3. Clear only each other profile's local `openai-codex` shadows so they use global fallback.

Do not copy the same refresh token across machines. Local Mac and z9t-hub should each have their own machine-local canonical source profile, because two machines refreshing the same OAuth session can invalidate each other. When scripts run inside Hermes, do not trust `Path.home()`/`$HOME` blindly: Hermes may point HOME at a profile sandbox (`~/.hermes/profiles/<profile>/home`), so filesystem repair scripts must resolve the real account home before touching `~/.hermes`.

## When to Use

- A dormant Hermes profile asks for Codex auth even though another profile on the same machine works.
- `hermes --profile <name> auth list` shows stale/expired `openai-codex` entries in several profiles.
- Max has just validated a source profile and asks to authenticate/federate the other profiles.

Do not use this to merge unrelated provider credentials or to overwrite whole `auth.json` files.

## Script

The bundled script is at:

```bash
scripts/hermes_codex_auth_federate.py
```

It is dry-run by default. It prints only expiry/status and short hashes of refresh tokens; it does not print token values.

Run from the skill directory or pass the full script path.

## Local Mac recipe

After Max validates `soop` on the local Mac:

```bash
/Users/max/.hermes/hermes-agent/venv/bin/python scripts/hermes_codex_auth_federate.py --source-profile soop
/Users/max/.hermes/hermes-agent/venv/bin/python scripts/hermes_codex_auth_federate.py --source-profile soop --apply
```

This updates every local profile that already has or uses Codex. Use `--profiles name1 name2` only when deliberately limiting scope.

## One command for local + Z

After Max validates one source profile on each machine, run one local command to update both machines. This does not copy tokens between machines; it federates local profiles from local `soop` and Z profiles from Z `zsoop`.

```bash
/Users/max/.hermes/hermes-agent/venv/bin/python scripts/hermes_codex_auth_federate.py --source-profile soop --also-z --z-source-profile zsoop
/Users/max/.hermes/hermes-agent/venv/bin/python scripts/hermes_codex_auth_federate.py --source-profile soop --also-z --z-source-profile zsoop --apply
```

If Z has not yet validated `zsoop` but another Z profile is validated, use that as `--z-source-profile` temporarily, e.g. `noel-knowall`.

## z9t-hub recipe

On z9t-hub, use the profile Max validated on Z. Prefer `zsoop` once it has been authenticated; otherwise use whichever Z profile has a valid Codex token, e.g. `noel-knowall` was used during the initial repair.

```bash
/home/z9t-hub/.hermes/hermes-agent/venv/bin/python scripts/hermes_codex_auth_federate.py --source-profile zsoop
/home/z9t-hub/.hermes/hermes-agent/venv/bin/python scripts/hermes_codex_auth_federate.py --source-profile zsoop --apply
```

If running remotely from the local machine:

```bash
ssh z9t-hub '/home/z9t-hub/.hermes/hermes-agent/venv/bin/python /home/z9t-hub/.hermes/profiles/zsoop/skills/devops/hermes-codex-auth-federation/scripts/hermes_codex_auth_federate.py --source-profile zsoop --apply'
```

## What the script changes

With `--apply`, the script:

- backs up touched files under `~/know/fleet/backups/hermes-codex-auth-federate-<timestamp>/`;
- copies the source profile's `providers.openai-codex` and/or `credential_pool.openai-codex` into global `~/.hermes/auth.json`;
- removes only `providers.openai-codex` and `credential_pool.openai-codex` from other profiles that already use/have Codex state;
- preserves `active_provider: openai-codex` for profiles already configured/active for Codex.

Optional flag:

```bash
--set-codex-config
```

This normalizes Codex config for profiles already configured/active for Codex. Do not use it to force non-Codex profiles unless Max asks.

## Verification

After apply, spot check profiles:

```bash
hermes --profile runner auth list | sed -n '/openai-codex/,+3p'
hermes --profile soop auth list | sed -n '/openai-codex/,+3p'
```

On Z:

```bash
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes --profile zsoop auth list | sed -n '/openai-codex/,+3p'
/home/z9t-hub/.hermes/hermes-agent/venv/bin/hermes --profile zscout auth list | sed -n '/openai-codex/,+3p'
```

Expected result: each Codex-enabled profile lists one `openai-codex` `device_code` credential, but its local profile `auth.json` no longer contains stale `openai-codex` token copies.

## Common Pitfalls

1. Using a source profile that is not actually authenticated. Dry-run must show source `state=yes` and/or `pool>0` with a non-expired Codex entry.
2. Copying local Mac tokens to z9t-hub or the reverse. Use one auth per machine.
3. Removing unrelated provider credentials. Only touch `openai-codex` keys.
4. Treating `active_provider` as proof of auth. It only selects a provider; tokens live under provider state/pool.
5. Re-running `hermes auth` in every profile. That recreates local shadows and causes the same divergence later.

## What Did Not Work

- Per-profile copied Codex token state worked temporarily but left multiple refresh-token copies that diverged and expired independently.
- Running auth individually in every dormant profile is slow and recreates the local-shadow problem.
- Sharing one refresh token between the local Mac and z9t-hub is unsafe because independent refreshes can invalidate each other.

## Verification Checklist

- [ ] Source profile is authenticated and validated by Max.
- [ ] Dry-run shows source Codex material without exposing token values.
- [ ] `--apply` created a backup under `~/know/fleet/backups/`.
- [ ] Spot-checked at least two target profiles with `hermes --profile <name> auth list`.
- [ ] Did not change non-Codex profile model configs unless explicitly requested.
