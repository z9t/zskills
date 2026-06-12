---
name: home-backup-recombination
description: "Recombine fragmented home directory backups from a mix of root tarballs and extracted 'Users X' directories. Used after migrations where home content was split across phase tarballs and intermediate extraction dirs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [backup, home-directory, tarball, migration, restore, rsync]
    related_skills: [openclaw-migration, writing-plans]
---

# Home Backup Recombination

Recombine a fragmented home directory from:
- **Root tarballs** — per-component archives (e.g., `phase2_home_private__dot_hermes.tar`, `phase2_home_private__dot_claude.tar`) extracted directly to the target tree
- **"Users X" directories** — intermediate extracted pieces (named `Users`, `Users 2`, `Users 3`…) that were extracted from phase1 migration packs and need to be overlaid onto the restored tree

The pattern emerges in migration archives where content was split across phase tarballs and intermediate extraction steps.

## When to use this skill

Triggered when the user says "recombine these tarballs", "restore from backup fragments", "merge these Users X dirs", or similar.

## Core method

```
assess → plan → extract-root-tarballs → rsync-users-x-pieces → verify
```

### 1. Assess the archive structure

Before touching anything, map what's present:

**Root tarballs** — named like `phase*__<component>.tar`. These extract directly to `Users/<user>/`.

**"Users X" directories** — directories named `Users`, `Users 2`, `Users 3`… each containing a `z9t/` subdirectory with partial home content. Most are sparse (single files like `._*` or `._bin`) but some contain real dirs (`.claude/`, `.hermes/`, `.ssh/`, `.config/`, `Documents/Codex/`).

Shell loop to quickly inventory:
```bash
for d in "/path/to/TAR_ARCHIVES/Users"*; do
  echo "=== $(basename "$d") ==="
  ls -la "$d/z9t/" 2>&1 | grep -v '^total\|^d\|^ls:'
done
```

### 2. Identify what goes where

From the inventory, determine:
- Which content is ONLY in tarballs (e.g., `dot_hermes`, `dot_claude`, `dot_codex` — typically large)
- Which content is in extracted Users X dirs (e.g., `.hermes/` from `Users 14`, `.claude/` from `Users 11`)
- Which is sparse (a single `._*` AppleDouble file — these are harmless side-effects, don't need merging)

**Key insight:** The big content (gigabytes of logs, skills, databases) lives inside the tarballs. The Users X dirs contain either: (a) dirs that tarballs didn't include, or (b) dirs that were extracted separately as part of a phase1 migration flow and need to be rsynced in.

### 3. Extract root tarballs

Extract small tarballs first (faster feedback, establishes structure):
```bash
cd /path/to/restored
tar -xvf "/path/to/TAR_ARCHIVES/phase2_home_private__dot_bash_profile.tar"
tar -xvf "/path/to/TAR_ARCHIVES/phase2_home_private__dot_gitconfig.tar"
# ... etc for 1-entry tarballs
```

For large tarballs (hundreds of MB+), run as background processes with `notify_on_complete`:
```bash
terminal(command="cd /path/to/restored && tar -xvf \"/path/to/large.tar\" 2>&1 | tail -5",
         background=True, notify_on_complete=True, timeout=900)
```

Run multiple large extractions in parallel as separate background processes.

### 4. Rsync Users X pieces into place

For each Users X dir with real content, rsync it into the restored tree:
```bash
rsync -av "/path/to/TAR_ARCHIVES/Users 6/z9t/bin/" "/path/to/restored/Users/max/bin/"
rsync -av "/path/to/TAR_ARCHIVES/Users 11/z9t/.claude/" "/path/to/restored/Users/max/.claude/"
rsync -av "/path/to/TAR_ARCHIVES/Users 14/z9t/.hermes/" "/path/to/restored/Users/max/.hermes/"
```

Use rsync (not cp) because:
- Handles sparse AppleDouble files (`._*`) gracefully
- Shows progress and preserves permissions
- Can re-run safely if interrupted

### 5. Verify

```bash
du -sh /path/to/restored/Users/max/* | sort -h
ls /path/to/restored/Users/max/
```

Expected restored tree should have: `bin/`, `Documents/`, `ssh/`, `.agent-bus/`, `.agents/`, `.claude/`, `.config/`, `.hermes/`, `.local/`, dotfiles (`.bash_profile`, `.gitconfig`, `.zprofile`, `.zshrc`).

## Pitfalls

- **Don't re-extract from Users X dirs using tar** — the `._*` files are AppleDouble metadata, not real content. Rsync the actual content dirs instead.
- **Large tarball extractions timeout** the inline terminal tool. Threshold: if estimated extraction time > ~300s, use `background=True` + `notify_on_complete=True` immediately, not after a failed inline attempt. For very large tarballs (5GB+), run at most 2-3 in parallel to avoid I/O thrashing.
- **Verify the target destination has space** before starting. Large home dirs (5GB+ hermes alone) need adequate headroom.
- **Parallel background extractions may contend for disk I/O**. Run 2-3 in parallel; more will thrash.

## When the user says "recombine" with no further instruction

This skill assumes: merge all pieces into `/Volumes/AA/m2/restored/Users/max/`. If the user wants a different output location or a different strategy (e.g., just inspect or re-pack without extracting), ask before proceeding.