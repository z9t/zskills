# Profile Distributions — Quick Reference

Packages a complete Hermes agent (personality, skills, config, skin) as a git
repository. One-command install. Git-native versioning.

## Structure

```
my-agent/
├── distribution.yaml    # {name, version, description, author, env_vars}
├── SOUL.md              # personality / system prompt
├── config.yaml          # model, toolsets, plugins, hooks
├── skills/              # bundled skills (optional)
├── skins/               # custom skin (optional)
├── .env.EXAMPLE          # API key template (committed)
├── .gitignore            # excludes .env
└── README.md
```

## distribution.yaml

```yaml
name: my-agent
version: 0.1.0
description: What it does
author: You
env_vars:
  - OPENAI_API_KEY
  - DEEPSEEK_API_KEY
```

## Install

```bash
hermes profile install github.com/you/my-agent
```

This clones the repo into the profiles directory, sets up the skeleton.
User then copies `.env.EXAMPLE` → `.env` and fills in keys.

## Use

```bash
hermes -p my-agent chat
```

## Update

```bash
hermes profile update my-agent
```

Pulls latest from git. User's sessions, memories, and `.env` are untouched.

## When to Use

- Sharing a specialised agent with a team or community
- Deploying the same agent to multiple machines
- Iterating on an agent — recipients pull updates
- Building an agent as a product (opinionated defaults, curated skills, tuned prompts)

## When NOT to Use

- Backing up a profile for yourself → `hermes profile export/import`
- Sharing API keys → `.env` is excluded by `.gitignore`
- Sharing memories/sessions → those are user data, never in the repo

## Key Rules

- `.env.EXAMPLE` MUST be committed (the installer copies it)
- `.env` MUST be in `.gitignore`
- `auth.json` and `.env` are deliberately excluded from distributions
- Only ONE distribution can be active per profile
- Git tags = versions. Push a tag for recipients to see `hermes profile update` pick it up
