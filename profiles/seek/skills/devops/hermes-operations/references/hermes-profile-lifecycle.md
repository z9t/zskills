# Hermes Profile Lifecycle

## Creating a Profile (properly)

```bash
# Clone from existing profile (best practice — preserves config, keys, skills)
hermes profile create <new-name> --clone-all --clone-from <source>
hermes profile alias <new-name> --name <alias>
hermes profile describe <new-name> --description "Role description for Kanban routing"

# Or create from scratch
hermes profile create <name>
hermes profile alias <name> --name <alias>
hermes profile describe <name> --description "..."
```

## Renaming

```bash
hermes profile rename <old-name> <new-name>
```
Profile names normalize to lowercase internally. The alias script also normalizes to lowercase.

## Alias Management

`hermes profile alias <name> --name <alias>` creates a script at `~/.local/bin/<alias>`.
- The alias name IS normalized to lowercase by the CLI.
- To create a mixed-case alias (e.g. `ZBuilder`), write the script manually:
  ```bash
  echo '#!/bin/sh\nexec hermes -p <lowercase-name> "$@"' > ~/.local/bin/ZBuilder
  chmod +x ~/.local/bin/ZBuilder
  ```

## Archiving (cleanup with session/skill preservation)

```bash
# 1. Copy sessions and skills to archive
cp ~/.hermes/sessions/<profile>.db ~/archived-profiles/<profile>/
cp -r ~/.hermes/skills/<profile> ~/archived-profiles/<profile>/skills/

# 2. Delete the profile (requires interactive confirmation — pipe name to it)
echo "<profile>" | hermes profile delete <profile>

# 3. Or manual deletion (if hermes profile delete fails)
rm -rf ~/.hermes/profiles/<profile>
rm -f ~/.local/bin/<profile>
```

## Common Pitfalls

- `hermes profile create --clone --clone-from <source>` clones CONFIG only. Use `--clone-all` to clone all state including sessions and skills.
- Never manually copy config directories for renames — always use `hermes profile rename`. Manual copies miss internal references.
- Watching `hermes profile delete` requires typing the profile name to confirm. Piping with `echo "<name>"` works in scripts.
- After renaming, Kanban cards assigned to the old name won't auto-update. Reassign manually via `hermes kanban reassign`.
