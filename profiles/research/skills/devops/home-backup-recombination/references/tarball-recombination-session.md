# Tar archive recombination session — /Volumes/AA/m2/TAR_ARCHIVES

## What was there

19 root tarballs:
- 5 phase1 packs (~1.7GB total): `claude_migration_private`, `cloudflare_browser_skills`, `codex_m2_migration_private`, `codex_m2_migration_safe`, `codex_m2_migration_sessions`
- 14 phase2 tarballs (~10GB total): `dot_hermes` (5GB), `dot_codex` (1.8GB), `dot_local` (1.6GB), `dot_config` (630MB), `dot_claude` (666MB), `dot_ssh` + smaller dotfile tarballs

19 "Users X" directories: `Users`, `Users 2` … `Users 19`, each with `z9t/` subdirectory.
Settled inventory by examining each Users X/z9t/ dir:

| Dir | Content |
|-----|---------|
| Users 2-5 | Documents/Codex/ (phase1 extraction byproducts) |
| Users 6 | bin/ |
| Users 7 | .agent-bus/ |
| Users 8 | .agents/ |
| Users 9 | .bash_profile |
| Users 10 | ._.codex (AppleDouble sparse, no real content) |
| Users 11 | .claude/ (full, 29K entries) |
| Users 12 | .gitconfig |
| Users 13 | .config/ (qBittorrent, rclone, gh, starship, karabiner, iterm2, cmux, etc.) |
| Users 14 | .hermes/ (full, 129K entries, 5GB) |
| Users 15 | .local/ |
| Users 16 | .ssh/ (real content, not the sparse 4KB stub) |
| Users 17-18 | .zprofile, .zshrc |
| Users 19 | .ssh/ |

Users 16 and Users 19 both had .ssh/ — they had the real content in both.

## Approach used

1. Created target dir `/Volumes/AA/m2/restored/`
2. Extracted 4 small 1-entry tarballs inline (.bash_profile, .gitconfig, .zprofile, .zshrc)
3. Extracted medium tarballs inline (~5-10 min each): .config, .ssh/, ssh/, .agent-bus, .agents, bin
4. For large tarballs (dot_local 1.6GB, dot_hermes 5GB, dot_codex 1.8GB, dot_claude 666MB): used `background=True` + `notify_on_complete=True`
5. Rsynced extracted Users X real-content dirs on top of the restored tree

## Polling pattern

When monitoring background long-running processes, the `poll` action on the process object is the correct approach, not repeatedly calling terminal with short commands. Used:

```python
process(action='poll', session_id='proc_...')
```

The `process` tool returns `status`, `uptime_seconds`, `output_preview`. `poll` returns current state without waiting.

## Outcome

At session end:
- 4 background processes still running: dot_local extract, dot_hermes extract, dot_codex extract
- Restored tree partially populated: bin/, ssh/, Documents/ (2.8GB from phase1 packs), some dotfiles
- dot_claude, dot_hermes, dot_codex, dot_local still being extracted
- Users X dirs with real content mostly rsynced in