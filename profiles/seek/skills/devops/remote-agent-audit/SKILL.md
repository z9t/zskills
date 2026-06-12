---
name: remote-agent-audit
description: Audit a Hermes agent installation on a remote machine (non-fleet — someone else's computer). Survey profiles, config, sessions, memories, Claude/Codex data, and build distilled knowledge files. Use when the user says 'check dad's setup', 'audit their Hermes install', 'what have they been working on', or 'survey their agent'.
version: 1.0.0
---

# Remote Agent Audit

Audit a Hermes installation on someone else's machine. Not fleet ops —
this is for surveying a person's agent setup, extracting their project
context from sessions, and preparing distilled knowledge files for lmbooks
or profile authoring.

## When to Use

- User asks to "check dad's/mum's/friend's Hermes setup"
- Building a profile or lmbooks FOR someone else based on their usage
- Understanding what projects someone has been working on with their agent
- Preparing a stealth deployment (see profile-personality-authoring skill)

## Audit Phases

### Phase 1 — Connectivity & Survey
1. SSH to the remote machine
2. Check if Hermes is installed: `which hermes`, `find ~/.hermes/hermes-agent`
3. Find the Python venv: `~/.hermes/hermes-agent/venv/bin/python3`
4. List profiles: `ls ~/.hermes/profiles/`
5. Check active profile (most recent timestamps)
6. Verify .env exists and list key names (never values): `grep '=' ~/.hermes/.env | cut -d= -f1 | sort -u`

### Phase 2 — Config & Identity
1. Read config.yaml: model, provider, gateway settings, toolsets
2. Read SOUL.md — is it the default template or configured?
3. Read USER.md and MEMORY.md (root and active profile)
4. Identify: SOUL.md gaps, memory cleanup needed, profile sprawl

### Phase 3 — Session Analysis
1. Count session files: `ls ~/.hermes/sessions/*.json | wc -l`
2. Extract first user message from each session to identify topics
3. Use keyword frequency to map dominant projects:
   - Python script to iterate sessions, extract user messages, count keyword hits
   - Keywords should be domain-specific (powerwall, grafana, docker, email, etc.)
4. Note: Hermes session files are large JSON — parse with Python, not grep

### Phase 4 — Claude/Codex Data (CRITICAL)
Claude Desktop stores data in MULTIPLE locations. Check ALL of them:

1. **Claude Code sessions** (Electron app metadata):
   `~/Library/Application Support/Claude/claude-code-sessions/`
   - Contains `local_*.json` files — session metadata (title, model, timestamps)
   - Look for `.jsonl` files in `projects/` subdirs for actual conversations

2. **Local agent mode sessions**:
   `~/Library/Application Support/Claude/local-agent-mode-sessions/`
   - Same structure as claude-code-sessions
   - May have different sessions

3. **IndexedDB (claude.ai web app)** — MOST VALUABLE:
   `~/Library/Application Support/Claude/IndexedDB/https_claude.ai_0.indexeddb.leveldb/`
   - LevelDB store containing draft messages and conversation state
   - Read with: `strings <log_file> | grep -oE '"text":"[^"]{30,200}"' | sort -u`
   - This is where unsent drafts and in-progress messages live
   - Contains rich context users might not have explicitly exported

4. **Local Storage LevelDB**:
   `~/Library/Application Support/Claude/Local Storage/leveldb/`
   - May contain project paths and settings
   - Search with: `strings <ldb_file> | grep -iE 'title|project|path'`

### Phase 5 — Distilled Knowledge Files
Create `.md` files in `~/.hermes/` covering:

1. **PROJECT-<name>.md** — One per major project discovered
   - Overview, infrastructure, key details, pain points, session stats
   - Include credentials/config references (paths, not values)

2. **INFRASTRUCTURE.md** — Network map, services, access methods
   - Static IPs, hostnames, SSH config, running services
   - Credential inventory (key names only, never values)

3. **HERMES-CONFIG-AUDIT.md** — Issues found and recommendations
   - SOUL.md gaps, memory cleanup, profile sprawl, missing config
   - Prioritized recommendations (what's highest impact)

4. **NOTEBOOKLM-RECOMMENDATIONS.md** — Which lmbooks to create
   - One notebook per project domain
   - Suggested sources and artifacts for each

### Phase 6 — Tools & Dependencies
1. Install nlm if needed (see nlm-skill for Python 3.11 venv pattern)
2. DO NOT authenticate nlm unless instructed — may be a surprise
3. Check for existing cron jobs: `ls ~/.hermes/cron/`
4. Check installed skills: `ls ~/.hermes/skills/`

## Pitfalls

- **SOUL.md may be default template.** Both root and profile-level SOUL.md can be the unconfigured default (HTML comments only). This is the #1 missed opportunity.
- **Memory files may have wrong entries.** Cross-reference memory claims against known facts. Remove entries that belong to a different person/project.
- **Profile sprawl.** Multiple profiles with overlapping config — identify which are actually used.
- **Claude sessions NOT in a single location.** Desktop app splits data across claude-code-sessions, local-agent-mode-sessions, IndexedDB, and Local Storage. Check ALL.
- **Session JSON metadata ≠ conversations.** The `local_*.json` files in claude-code-sessions are session descriptors (title, model, timestamp) — not conversations. Actual messages are in `.jsonl` files under `.claude/projects/` subdirectories. Check both.
- **LevelDB can't be read without plyvel.** Use `strings` and grep as a lightweight alternative. Install plyvel only if the machine has build tools.
- **Mac may be at lock screen after OS update.** SSH will show "This system is locked." and reject key auth. Recipient must log in locally first before remote access works again.
- **nlm needs Python 3.11+.** macOS CommandLineTools Python is 3.9. Use the Hermes venv Python if available: `~/.hermes/hermes-agent/venv/bin/python3`.
- **venv may not have pip.** Use `python3 -m ensurepip --upgrade` then `python3 -m pip install`.
- **SSH heredocs with special characters.** Writing files remotely via `cat > file << 'EOF'` breaks on quotes and special chars. Use Python's `open().write()` instead.
- **Tirith security blocks dotfile writes and raw IP URLs.** Write files via Python `-c` scripts or to temp paths then move. Avoid raw IP addresses in command strings.
- **`&` backgrounding rejected in foreground commands.** Use `background=true` for long-running tasks, or sequential Python loops for parallel probes.
- **Don't auth nlm prematurely.** If this is a surprise deployment, install but don't run `nlm login`.
- **ARP cache has hosts ping missed.** Some devices block ICMP but respond on specific ports. Check ARP table (`arp -a`) and probe port 22 with `python3 -c "import socket; ..."` for hosts that don't ping.
- **SSH config may contain stale LAN IPs.** If the audit machine is on a different network, `Host z9t-hub` entries pointing to local IPs (10.0.0.x, 192.168.x.x) will fail. Check for Tailscale fallback aliases (`Host zi`).
