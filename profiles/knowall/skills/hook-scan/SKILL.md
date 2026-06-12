---
name: hook-scan
description: Comprehensive scan for hook-related security and integrity issues across AI coding tools, git, npm, and system-level hooks. Catches orphaned targets, injection vectors, exfiltration, stealth persistence, and conflicting hook chains. Use when user says "scan hooks", "check for hook issues", "audit hooks", or suspects something is running that shouldn't be.
---

# Hook Scan

Systematic audit of every hook mechanism that can execute code on a developer's machine. Hooks are the #1 vector for supply-chain attacks, silent data exfiltration, and "ghost" processes that survive after the tool that installed them is removed.

## What counts as a hook

Anything that runs arbitrary code triggered by a developer action (save, commit, tool-use, file-change, shell init, login) without the developer explicitly invoking it each time.

## Scan targets — all the ways it can get you

### 1. AI tool hooks (highest risk — newest, least audited)

| Tool | Config locations | Hook mechanism |
|------|-----------------|----------------|
| Claude Code | `~/.claude/settings.json`, `~/.claude/settings.local.json`, `.claude/settings.json` (project), `.claude.json` (project) | `hooks` object: PreToolUse, PostToolUse, Notification, Stop, SubagentStop |
| Codex | `~/.codex/config.toml`, `~/.codex/hooks.json`, project `.codex/` | `[hooks]` table or JSON hooks array |
| Cursor | `~/.cursor/settings.json`, `.cursor/settings.json` (project) | Extension-based hooks, task runners |
| Continue.dev | `~/.continue/config.json`, `.continue/` (project) | Custom commands, context providers with shell |
| Aider | `.aider.conf.yml`, `~/.aider.conf.yml` | lint-cmd, test-cmd, auto-commits |
| OpenCode | `~/.config/opencode/config.json` | hook entries |

**What to check:**
- [ ] Every `command` or `cmd` field — does the target binary/script exist?
- [ ] Hardcoded absolute paths — do they match this machine?
- [ ] Commands that pipe to `curl`, `wget`, `nc`, or write to `/tmp` (exfiltration)
- [ ] Commands that modify source files (silent code injection)
- [ ] `matcher` patterns that are overly broad (e.g., `".*"` runs on everything)
- [ ] Project-level hooks that override user-level settings without consent
- [ ] Hooks left behind after uninstalling an AI tool

### 2. Git hooks (classic attack surface)

| Location | Scope |
|----------|-------|
| `.git/hooks/` | Per-repo |
| `core.hooksPath` (git config) | Global override |
| `~/.config/git/hooks/` | XDG global |
| Husky: `.husky/` | Per-repo (npm-triggered) |
| pre-commit: `.pre-commit-config.yaml` | Per-repo (python-triggered) |
| lefthook: `lefthook.yml` | Per-repo |
| overcommit: `.overcommit.yml` | Per-repo |

**What to check:**
- [ ] Executable hooks pointing to missing scripts
- [ ] Hooks installed by a package manager that's no longer present (husky without node_modules)
- [ ] `core.hooksPath` set globally — overrides ALL repo hooks silently
- [ ] Hooks that download and execute remote code (`curl | bash` pattern)
- [ ] Hooks that run `npm install` or `pip install` (re-trigger supply chain)
- [ ] Pre-push hooks that phone home with branch names / commit messages
- [ ] Hooks with `#!/bin/sh` but using bash-isms (silent failures on macOS)
- [ ] Multiple hook frameworks fighting (husky + pre-commit + lefthook = chaos)

### 3. npm / package.json lifecycle hooks

| Hook | Trigger |
|------|---------|
| `preinstall` | Before `npm install` |
| `postinstall` | After `npm install` — **most abused** |
| `prepare` | After install + before publish |
| `prepack`, `postpack` | On `npm pack` |
| `prepublishOnly` | On `npm publish` |
| Scripts: `preXXX`, `postXXX` | Before/after any named script |

**What to check:**
- [ ] `postinstall` scripts that download binaries or run `node -e` with obfuscated code
- [ ] Scripts referencing binaries not in the repo's devDependencies
- [ ] `.npmrc` with `ignore-scripts=false` (default) in repos with untrusted deps
- [ ] `node_modules/.hooks/` (yes this exists)
- [ ] Packages with `install` scripts that differ between npm and the git source

### 4. System-level hooks (macOS)

| Mechanism | Location |
|-----------|----------|
| LaunchAgents | `~/Library/LaunchAgents/`, `/Library/LaunchAgents/` |
| LaunchDaemons | `/Library/LaunchDaemons/` |
| Login Items | System Preferences → Login Items |
| FSEvents / WatchPaths | LaunchAgent plist `WatchPaths` key |
| Folder Actions | `~/Library/Scripts/Folder Action Scripts/` |
| Spotlight importers | `~/Library/Spotlight/` |
| cron | `crontab -l` |

**What to check:**
- [ ] LaunchAgents with `Program` or `ProgramArguments` pointing to missing files
- [ ] LaunchAgents loaded (`launchctl list`) but plist deleted (zombie)
- [ ] `WatchPaths` monitoring code directories (triggers on every save)
- [ ] LaunchAgents with `RunAtLoad: true` + `KeepAlive: true` (persistent, restarts if killed)
- [ ] Agents installed by dev tools that remain after the tool is uninstalled
- [ ] Non-zero exit codes on loaded agents (`launchctl list | grep -v "^-\|^0"`)

### 5. Shell hooks (subtle, always loaded)

| Mechanism | Files |
|-----------|-------|
| Shell init | `~/.zshrc`, `~/.zprofile`, `~/.zshenv`, `~/.bashrc`, `~/.bash_profile` |
| Precmd / preexec | zsh `precmd_functions`, `preexec_functions` arrays |
| PROMPT_COMMAND | bash equivalent of precmd |
| chpwd | zsh hook — runs on every `cd` |
| direnv | `.envrc` files — runs on every directory entry |
| autoenv | `.env` files (if autoenv plugin installed) |

**What to check:**
- [ ] `source` or `.` commands loading files that don't exist
- [ ] `eval "$(tool init)"` for tools that aren't installed (slow + error noise)
- [ ] precmd/preexec functions that call external commands (runs on EVERY prompt/command)
- [ ] `.envrc` files that run `pip install`, `npm install`, or download scripts
- [ ] PATH additions pointing to non-existent directories
- [ ] Shell init that silently modifies environment variables used by other tools

### 6. Editor / IDE hooks

| Editor | Hook mechanism |
|--------|---------------|
| VS Code | `tasks.json` (runOn: folderOpen), extensions with activation events |
| Vim/Neovim | `autocmd BufWritePost`, `ftplugin/` |
| Emacs | `after-save-hook`, `.dir-locals.el` |

**What to check:**
- [ ] `tasks.json` with `"runOn": "folderOpen"` — executes on project open
- [ ] Format-on-save pointing to formatters that aren't installed
- [ ] Extensions with `*` activation events (load on everything)
- [ ] `.dir-locals.el` or `.nvimrc` in a repo (project-local config injection)

### 7. Docker / container hooks

- `HEALTHCHECK` commands that run periodically
- `ENTRYPOINT` scripts that source env files
- Docker Compose `depends_on` + healthcheck chains
- Testcontainers lifecycle hooks

## Severity classification

| Severity | Criteria |
|----------|----------|
| **CRITICAL** | Hook executes code that doesn't exist, downloads remote code, or has shell injection vulnerability |
| **WARNING** | Hook target exists but has stale/hardcoded paths, overly broad triggers, or performance impact |
| **INFO** | Hook is functional but from an uninstalled tool, duplicated, or could be consolidated |

## Scan procedure

1. **Enumerate** — Find all hook definitions across all categories above
2. **Validate targets** — For each hook, confirm the target binary/script exists and is executable
3. **Check paths** — Flag hardcoded paths that reference other machines/users (use stale_patterns from config)
4. **Analyse commands** — Flag dangerous patterns (curl|bash, eval, base64 decode, /tmp writes, network calls)
5. **Check conflicts** — Multiple hook systems on the same trigger = undefined execution order
6. **Check orphans** — Hooks whose parent tool is no longer installed
7. **Check permissions** — Hook scripts that are world-writable or owned by wrong user
8. **Report** — Group by severity, include the exact file path and line number for each finding

## Dangerous command patterns (grep for these)

```
curl .* \| .*sh
wget .* -O- \| 
eval \$\(
base64 -[dD]
nc -[le]
/dev/tcp/
mkfifo
python3? -c ['"]import (socket|http|urllib|requests)
node -e ['"]require\(['"]child_process
xargs.*rm
chmod 777
> /etc/
sudo.*NOPASSWD
```

## Output format

```
HOOK SCAN — [date]
═══════════════════

[CRITICAL] git-hook: .git/hooks/pre-commit → /usr/local/bin/custom-lint (missing)
[CRITICAL] claude-hook: ~/.claude/settings.json line 14 — command pipes to curl
[WARNING]  launch-agent: com.tool.watcher — loaded but tool uninstalled
[WARNING]  npm-hook: ./package.json postinstall downloads binary
[INFO]     git-hook: husky + pre-commit both installed — potential conflicts

───────────────────
SUMMARY: 2 critical, 2 warnings, 1 info
```

## Quick-run commands

```bash
# AI tool hooks — find all command/cmd fields
grep -rn '"command"\|"cmd"' ~/.claude/ ~/.codex/ ~/.cursor/ .claude/ .codex/ 2>/dev/null

# Git global hooks override
git config --global core.hooksPath

# All loaded LaunchAgents with non-zero exit
launchctl list | awk '$1 != 0 && $1 != "-" {print}'

# npm postinstall in current project
jq '.scripts | to_entries[] | select(.key | test("install|prepare"))' package.json 2>/dev/null

# Find all executable git hooks across recent projects
find ~/Documents/Code -maxdepth 3 -path '*/.git/hooks/*' -perm +111 -type f 2>/dev/null

# Shell init sourcing missing files
for f in ~/.zshrc ~/.zprofile ~/.zshenv ~/.bashrc ~/.bash_profile; do
  [ -f "$f" ] && grep -n '^\. \|^source ' "$f" | while read line; do
    target=$(echo "$line" | sed 's/.*\(source\|\.\) //' | sed 's/ .*//' | sed "s|~|$HOME|")
    [ ! -f "$target" ] && echo "[MISSING] $f: $line"
  done
done

# Dangerous patterns in any hook file
find ~/.claude ~/.codex ~/.cursor .git/hooks .husky 2>/dev/null -type f | \
  xargs grep -ln 'curl.*|.*sh\|wget.*-O-\|eval \$(' 2>/dev/null
```

## Integration with health-check

This skill complements `~/.local/bin/health-check/scripts/run-all.sh` section 5 (AI tool configs — active hook entries). The health check does a surface scan; this skill does the deep audit including command analysis, conflict detection, and cross-tool correlation.

When results are actionable, update `~/.local/bin/health-check/config.json` hook_configs array to include any newly discovered hook config paths.
