# Profile Operations Reference

## Renaming a Profile
Use `hermes profile create --clone-from <oldname> <newname>`, then delete the old one.

```bash
hermes profile create --clone-from old-name new-name
```

On z9t-hub:
```bash
ssh Z 'export PATH="$HOME/.local/bin:$HOME/.hermes/profiles/zsoop/hermes-agent/venv/bin:$PATH"
hermes profile create --clone-from old-name new-name'
```

## Setting an Alias
```bash
hermes profile alias <profile-name> --name <short-name>
```
Creates wrapper at `~/.local/bin/<short-name>`. Alias name must not conflict with system commands (e.g. `arch` conflicts with `/usr/bin/arch` on macOS).

## Setting a Description
Used by kanban for task routing. One to two sentences.

```bash
hermes profile describe <profile-name> --text "Description here"
```

## Writing a SOUL.md
Structure:
```markdown
## Purpose
One-two sentence description.

## Locations
- **Config:** ~/.hermes/profiles/<name>/
- **Skills:** paths
- **Knowledge:** paths

## Tools
tool_a, tool_b

## Behaviour
How to act, escalate, communicate.
```

## Active Profile (sticky default)
File at `~/.hermes/active_profile` controls which profile `hermes` uses without `-p`.
Without it, Hermes falls back to the last-used profile.

```bash
echo "zsoop" > ~/.hermes/active_profile
```

## .zshrc Aliases
For local profiles:
```bash
alias evalup="eval update && eval"
alias evalmod="eval model && eval"
alias evalupmod="eval update && eval model && eval"
```

For z9t-hub profiles via SSH:
```bash
alias oup="Z 'hermes update --profile theo-netops && hermes --profile theo-netops'"
```

## Profile Listing
```bash
hermes profile list
```
Shows name, model, gateway status, alias, distribution version.
