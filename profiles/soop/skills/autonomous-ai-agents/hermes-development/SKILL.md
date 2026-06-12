---
name: hermes-development
description: "Class-level Hermes Agent development and configuration: CLI, config, providers, tools, skills, plugins, gateway, and in-repo skill authoring."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [hermes, configuration, cli, skills, plugins, providers, gateway]
---

# Hermes Development and Configuration

Use this umbrella whenever the user asks to configure, set up, troubleshoot, extend, or contribute to Hermes Agent: CLI commands, config, profiles, models/providers, tools, skills, plugins, voice/gateway, MCP, or in-repo skill authoring.

## Source of truth

The latest docs at `https://hermes-agent.nousresearch.com/docs` are authoritative. Load this skill for workflow shape, then consult the docs for exact current commands when needed.

## Configuration workflow

1. Identify active profile and Hermes home before writing.
2. Prefer `hermes config set/get` and documented commands over ad-hoc file edits.
3. For tools/providers/plugins, verify with `hermes tools`, CLI health checks, or a small real invocation.
4. Do not edit another profile's skills/plugins/cron/memories unless the user explicitly asks.

## Skill authoring

Class-level skills should have YAML frontmatter, a clear trigger/description, actionable steps, pitfalls, and verification. Put reusable detailed material in:

- `references/` for domain notes/API excerpts/repro recipes.
- `templates/` for files meant to copy and modify.
- `scripts/` for reusable probes or validators.
- `assets/` for static supporting media.

Avoid one-session-one-skill micro-entries; consolidate narrow session knowledge under an umbrella with labeled subsections.

## Troubleshooting Hermes

Gather exact command, profile, config path, logs, and error output. Reproduce minimally, consult docs, patch config or code, and verify with the real command that previously failed.

## Contribution workflow

When changing Hermes itself, inspect repo structure, run targeted tests/lints, keep changes scoped, and document compatibility/pitfalls in the relevant skill if the process is reusable.
