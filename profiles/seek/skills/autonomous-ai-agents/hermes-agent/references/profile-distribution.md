# Hermes Profile Distributions

Share a complete agent as a git repo. One command install.

## Directory Structure

```
my-agent/
├── distribution.yaml    # manifest: name, version, env-var requirements
├── SOUL.md              # agent personality / system prompt
├── config.yaml          # model, temperature, reasoning, tool defaults
├── skills/              # bundled skills
├── skins/               # bundled skins
├── .env.EXAMPLE         # env var template (safe to commit)
├── .gitignore           # exclude .env
└── README.md
```

## distribution.yaml

```yaml
name: my-agent
version: 0.1.0
description: What this agent does
author: Your Name
env_vars:
  - OPENAI_API_KEY
  - DEEPSEEK_API_KEY
```

## Install

```bash
hermes profile install github.com/user/my-agent
cp ~/.hermes/profiles/my-agent/.env.EXAMPLE ~/.hermes/profiles/my-agent/.env
# edit .env
hermes -p my-agent chat
```

## Update

```bash
hermes profile update my-agent
```

## Key Points

- **Git-based** — no build step. Push to GitHub, users install.
- **Tags are releases** — push a tag for versioned installs.
- **`.env.EXAMPLE` is committed** — shows required keys. `.env` is gitignored.
- **Skills dir** — any subdirectory under `skills/` is auto-discovered.
- **Config** — standard Hermes config.yaml, minus secrets.
- **Profile name** comes from `distribution.yaml` `name` field, not the repo name.
- **Private repos work** — uses existing git auth (SSH keys, gh CLI).

## What NOT to include

- `.env` with real keys
- `auth.json`
- `sessions/`, `logs/`, `memories/`, `cron/` (user data)
- Large binary files

## When to use a distribution

- Sharing a specialized agent with a team or community
- Deploying the same agent to multiple machines
- Iterating on an agent — users pull updates with one command
- Building an agent as a product

## When NOT to use

- Personal backup → `hermes profile export/import`
- Sharing API keys → each user brings their own
- Sharing conversations/memories → those are user data
