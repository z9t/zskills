---
name: hermes-operations
description: Deploy, package, skin, and distribute Hermes agents — profile distributions, dashboard theming, remote deployment via SSH, and end-user-facing agent design.
version: 1.0.0
category: devops
metadata:
  hermes:
    tags: [hermes, deployment, dashboard, skinning, profiles, packaging]
---

# Hermes Operations

Deploying, packaging, and skinning Hermes for end users. When you need to
ship a profile as a one-command install, theme the dashboard, or deploy
remotely via SSH — this is the playbook.

## When to Use

- Packaging a profile for distribution (`hermes profile install github.com/...`)
- Building a dashboard theme (YAML) or plugin (JS + manifest.json)
- Deploying a profile to a remote machine via SSH
- Designing an end-user-facing agent (subtle, single-entry-point, no jargon)

## Profile Distribution

A profile distribution is a git repo with:

```
<profile>/
├── distribution.yaml     # name, version, env_vars
├── SOUL.md               # personality
├── config.yaml           # model, toolsets, plugins, display
├── skills/               # bundled skills
├── cron/                 # bundled cron jobs (optional)
├── scripts/              # bundled scripts (optional)
├── skins/                # theme files (optional)
├── .env.EXAMPLE          # API key template
├── .gitignore            # excludes .env
└── README.md             # install + use instructions
```

Install: `hermes profile install github.com/<user>/<repo>`
Update: `hermes profile update <name>` — pulls new commits, preserves memories.

### Creating from an existing profile

```bash
# Clone config only (config.yaml, .env, SOUL.md — preserves credentials)
hermes profile create <target> --clone --clone-from <source>
# Full copy (all state including sessions, memories)
hermes profile create <target> --clone-all --clone-from <source>
```

### distribution.yaml format

```yaml
name: my-agent
version: 0.1.0
description: What this agent does
author: Your Name
env_vars:
  - OPENAI_API_KEY
  - ANTHROPIC_API_KEY
```

### Credential inheritance

When cloning via `--clone --clone-from <source>`, the new profile inherits
the source's model/auth credentials. This is critical — profiles created via
file copy alone won't have auth wired up. Always use `hermes profile create --clone`
when deploying to a new machine.

Pitfall: `scp` + manual config writing does NOT set up credentials.
The `hermes model` CLI sets up OAuth tokens that file copy misses.

## Dashboard Skinning

Two layers: themes (YAML, colors/typography/layout) and plugins
(JS bundles, new tabs, page overrides).

### Theme Quick Start

Drop a YAML file at `~/.hermes/dashboard-themes/<name>.yaml`:

```yaml
name: soop
label: SOOP
description: Austere warm browns

palette:
  background: "#1a1410"
  midground: "#c4a882"
  foreground: { hex: "#daa520", alpha: 0.25 }

typography:
  baseSize: "14px"

layout:
  radius: "0"
  density: compact

customCSS: |
  nav a[href="/analytics"], nav a[href="/models"],
  nav a[href="/config"], nav a[href="/env"],
  nav a[href="/docs"] { display: none !important; }
```

Select from the palette icon in the dashboard header. Themes switch live.

### Theme structure

| Section | Purpose |
|---|---|
| `palette` | 3-layer background/midground/foreground — drives all derived colors |
| `typography` | Font stacks, base size, line height, external font URLs |
| `layout` | Corner radius, density (compact/comfortable/spacious) |
| `layoutVariant` | `standard` (default) / `cockpit` (sidebar rail) / `tiled` (full width) |
| `componentStyles` | Per-component overrides (card, header, tab, badge, etc.) |
| `colorOverrides` | Specific shadcn token overrides (primary, destructive, ring, etc.) |
| `customCSS` | Raw CSS — hide tabs, add scanlines, custom animations |

### Hiding tabs

Use `customCSS` to hide tabs the end user won't need. Be conservative —
only hide admin/config tabs. Keep everything the user might discover useful.

```css
/* Hide admin-only tabs */
nav a[href="/analytics"],
nav a[href="/models"],
nav a[href="/config"],
nav a[href="/env"],
nav a[href="/docs"] { display: none !important; }
```

### Plugin Quick Start

Plugins extend the dashboard with custom pages and shell slots.

Directory: `~/.hermes/plugins/<name>/dashboard/`
Required files:
- `manifest.json` — name, label, icon, tab config, entry point
- `dist/index.js` — IIFE, registers via `window.__HERMES_PLUGINS__.register()`

Use the Plugin SDK (`window.__HERMES_PLUGIN_SDK__`) for React and components.
Never bundle React — it comes from the SDK.

### Plugin manifest

```json
{
  "name": "my-plugin",
  "label": "My Plugin",
  "icon": "Eye",
  "version": "1.0.0",
  "tab": {
    "path": "/my-plugin",
    "position": "after:skills",
    "override": "/"
  },
  "slots": ["sidebar"],
  "entry": "dist/index.js"
}
```

`tab.override: "/"` replaces the home page. `tab.hidden: true` registers
slots without adding a nav tab. `tab.position: "after:skills"` inserts
after the Skills tab.

### Building a custom home page

```javascript
(function () {
  "use strict";
  var SDK = window.__HERMES_PLUGIN_SDK__;
  var React = SDK.React;
  var Card = SDK.components.Card;
  var CardContent = SDK.components.CardContent;

  function MyHome() {
    return React.createElement(Card, null,
      React.createElement(CardContent, null,
        React.createElement("p", null, "Hello from my home page.")
      )
    );
  }

  window.__HERMES_PLUGINS__.register("my-plugin", MyHome);
})();
```

Available SDK components: Card, CardHeader, CardTitle, CardContent, Badge,
Button, Input, Label. Available hooks: useState, useEffect, useCallback,
useMemo, useRef, useContext, createContext.

## Remote Deployment via SSH

Pattern for deploying a profile to a remote Hermes installation.

### Prerequisites
- Hermes installed on remote machine
- SSH key configured
- Remote machine has git + network access

### Deploy steps

1. **Check remote Hermes version:**
   ```bash
   ssh <host> 'which hermes && hermes --version'
   ```

2. **Create profile with credential inheritance:**
   ```bash
   ssh <host> 'hermes profile create <name> --clone --clone-from <source>'
   ```
   This inherits auth from the source profile. Do NOT scp profiles created
   locally — credential files won't transfer correctly.

3. **Sync API keys:**
   ```bash
   scp ~/.hermes/.env <host>:~/.hermes/.env
   ```

4. **Deploy custom files:**
   ```bash
   scp config.yaml <host>:~/.hermes/profiles/<name>/config.yaml
   scp SOUL.md <host>:~/.hermes/profiles/<name>/SOUL.md
   ```

5. **Start gateway for autonomous operation:**
   ```bash
   ssh <host> 'hermes -p <name> gateway start'
   ```

## Fleet Deployment (Multi-Agent Orchestration)

Absorbed from the now-archived `hermes-fleet-deployment` skill. Covers designing and deploying coordinated agent fleets with multiple profiles.

### When to Deploy a Fleet

- Deploying a system for a non-technical user (Dad, client, team member)
- Multiple profiles need to collaborate on a Kanban board
- You need oversight (orchestrator), execution (workers), and specialist profiles
- The end user opens ONE interface — they never see agent names or routing

### Fleet Design Principles

1. **Minimum viable profiles** — Start with 2-3 profiles. Every additional profile is another thing the user could accidentally open.
2. **Single entry point** — The user opens ONE thing (Telegram, web chat, or dashboard). Behind it, the orchestrator routes to the right specialist.
3. **Names that aren't trying too hard** — Use names the user might organically discover. Don't name profiles after Greek muses.
4. **Personalities emerge, don't announce** — The system doesn't say "I'm your classical research agent." It occasionally drops a reference. If the user bites — continue. If not — let it rest.
5. **Never creepy** — Pattern learning is local only. "You usually check battery around now — 87%, all good" is useful. "You haven't listened to music in 3 days, everything OK?" is surveillance. Know the difference.

### Deployment Phases

**Phase A: Recon (Scout profile)** — Map the user's system before deploying: network layout, hardware specs, running services, API accessibility, Tailscale.

**Phase B: Orchestrator (SOOP profile)** — Set up Kanban board with auto-decompose, configure `kanban.orchestrator_profile`, wire gateway for Telegram/webhook delivery.

**Phase C: Workers + Specialists** — Clone worker profiles from the orchestrator: `hermes profile create <name> --clone --clone-from <source>`. Write SOUL.md for each worker. Keep them focused — one job per profile.

**Phase D: Dashboard** — Skin the Hermes dashboard for the user (hide admin tabs, show Kanban + status). Theme as appropriate for the user.

### Profile Roles (z9t fleet reference)

| Type | Example | Model | Role |
|------|---------|-------|------|
| Network ops | theo_netops | MiniMax-M2.7 | Service inventory, DNS, ports, Tailscale |
| Knowledge keeper | noel_knowall | MiniMax-M2.7 | Software docs, session archives, DB health |
| Recon | zscout | gpt-5.5 | SSH to remote systems, audits, fixes |
| Orchestrator | zsoop | gpt-5.5 | Task routing, Kanban oversight |

Prefer MiniMax for maintenance profiles (cheaper). Reserve GPT-5.5 for reasoning-heavy profiles. Never use OpenRouter for GPT-5.5 — it's too expensive via that provider.

 For SOUL.md authoring, use the existing `profile-personality-authoring` skill for detailed guidance.

 ## A2A Dispatcher — Kanban Bridge

 When the A2A server needs to dispatch tasks to profiles (rather than calling an LLM directly), replace the HermesExecutor with a KanbanDispatcher that creates Kanban tasks and polls for completion.

 ### Executor Rewrite

 ```python
 class KanbanDispatcher(AgentExecutor):
 KNOWN_PROFILES = {f.stem for f in CARDS_DIR.glob("*.json")}

 def _parse_target(self, message: str) -> str:
     m = re.match(r'@(\w[\w-]*)', message.strip())
     if m and m.group(1) in self.KNOWN_PROFILES:
         return m.group(1)
     return "hermes"  # default fallback

 async def execute(self, context, event_queue):
     prompt = context.get_user_input()
     target = self._parse_target(prompt)
     # ... create Kanban task, poll, return result
 ```

 ### Cross-Machine SSH Bridge

 When profiles live on different machines, the A2A server dispatches across machines via SSH:

 ```python
 LOCAL_PROFILES = KNOWN_PROFILES - Z_PROFILES
 LOCAL_HOST = "max@maxs-macbook-pro"  # user@tailscale-hostname

 def _create_kanban_task(self, target, message, a2a_task_id):
 if target in LOCAL_PROFILES:
     inner = f"{LOCAL_CLI} kanban create {shlex.quote(title)} ..."
     cmd = ["ssh", LOCAL_HOST, inner]
 else:
     cmd = [HERMES_CLI, "kanban", "create", title, "--body", message, ...]
 return subprocess.run(cmd, ...)
 ```

 Requirements: SSH key authorized on remote, Tailscale hostname, `shlex.quote()` for all args.

 ### Kanban DB Safety During Polling

 When the A2A server polls Kanban for task completion, it shares the DB with dispatcher and workers. To avoid corruption:
 - Open read-only: `sqlite3.connect("file:path?mode=ro", uri=True)`
 - Set WAL mode and busy timeout: `PRAGMA journal_mode=WAL; PRAGMA busy_timeout=2000`
 - Close connections immediately after each poll
 - Never hold a connection open during `asyncio.sleep()`
 - Poll interval: 3 seconds. Timeout: 10 minutes.

 ### A2A Message Format

 Method: `message/send`. Required fields:
 ```json
 {
 "messageId": "unique-id",
 "role": "user",
 "parts": [{"text": "@target your message here"}]
 }
 ```

 TaskStatus `message` field is `Message | None` — pass `message=None` or a proper Message object. Passing a dict fails Pydantic validation.

## Pitfalls

### Profile rename

```bash
hermes profile rename <old_name> <new_name>
```
Note: Hermes normalizes profile names to lowercase internally. The alias (wrapper script) can be uppercase: `hermes profile alias zbuilder --name ZBuilder` creates `~/.local/bin/zbuilder` (not ZBuilder). For uppercase alias scripts, write manually.

### Profile archive/cleanup
When removing unused profiles, archive sessions and skills first:
```bash
mkdir -p ~/know/fleet/archived-profiles/<name>
cp -r ~/.hermes/profiles/<name> ~/know/fleet/archived-profiles/<name>/config/
cp ~/.hermes/sessions/<name>.db ~/know/fleet/archived-profiles/<name>/
cp -r ~/.hermes/skills/<name> ~/know/fleet/archived-profiles/<name>/skills/ 2>/dev/null
rm -rf ~/.hermes/profiles/<name>
rm -f ~/.local/bin/<name>
```
This preserves sessions, skills, and config without losing data.

### Profile descriptions for Kanban
Set a description on profile creation for Kanban routing:
```bash
hermes profile create <name> --clone --clone-from <source> \
  --description "Kanban role: sign-off. Reviews and approves Stage 01+ outputs."
```
Descriptions are stored in `<profile_dir>/profile.yaml` and can be set post-creation via:
```bash
hermes profile describe <name> --text "One-line description of what this profile does"
```
Or by editing the file directly:
```yaml
description: 'Kanban role description here'
description_auto: false
```

- **Credential inheritance is Linux-sensitive.** File copies don't set up
  OAuth tokens. Always clone from a working profile.
- **API keys must be in the profile's .env.** The shared `~/.hermes/.env`
  may not be read by all profiles.
- **SSH key permissions** must be 600 on the remote machine.
- **Firewall/NAT** — Dad's Pi is on a local network behind a router.
  Tailscale solves this: install on both ends, SSH over Tailscale IP.
- **`hermes` not in PATH on non-interactive SSH.** SSH commands like
  `ssh host 'hermes profile create ...'` fail silently because the
  non-interactive shell doesn't source `~/.bashrc`/`~/.zshrc`.
  Always use the full path: find it with `which hermes` in an
  interactive SSH first, then use `export PATH=<bin_dir>:$PATH` or
  reference directly as `~/.hermes/profiles/<source>/hermes-agent/venv/bin/hermes`.
- **`hermes profile create` clones config from the source profile.**
  The new profile inherits the source's full config.yaml including
  provider, auth, and tool settings. You'll want to overwrite config.yaml
  and SOUL.md after creation to match the intended role.
- **Profile alias syntax.** `hermes profile alias <name> --name <alias>`
  creates a wrapper script at `~/.local/bin/<alias>`. The alias directory
  may not be in PATH — check and add if needed.
- **Profile alias conflicts.** `arch` conflicts with `/usr/bin/arch` (macOS
  system binary). Use `arche` or `archi` instead. `mia` may conflict with
  an existing alias if you create mia-ollama manually first. Always check
  `ls ~/.local/bin/` before creating aliases.
- **Seeding data directories.** After creating a profile, create any
  expected dirs (e.g., `/home/<user>/stat/network/` for service maps)
  and write initial files. The profile won't create these for you.
- **Verify after creation.** Run `cat SOUL.md`, `cat config.yaml`, and
  a test query (`hermes -p <name> chat -q "ping"`) to confirm the
  profile loads and responds before assuming it works.
- **Session JSON files off by default.** `write_json_snapshots: false` in
  `config.yaml` means agents can't read JSON session files from
  `~/.hermes/sessions/`. Data is still in `state.db`, but tools that need
  JSON files (like `session_search` or the daily research scanner) will
  find nothing. Set `write_json_snapshots: true` if JSON session access
  is needed.

## End-User Agent Design

When building an agent for a non-technical user (like Dad):

### Principles
- **One entry point.** Telegram or web chat. Not terminals, not Kanban commands.
- **Don't announce capabilities.** Features emerge naturally. "Oh, it can do
  that too" is better than "Here are your 10 AI agents."
- **Less is more.** Start with 2 features. Watch reaction. Add slowly.
- **Subtle over clever.** Gilgamesh quote once a week, not a daily etymology.
  Name the front door "Home," not some classical reference.
- **Impress the people around them.** If Tamara likes it, Dad's sold.

### What the user NEVER sees
- Agent names or profile switches
- Tool delegation or sub-agent spawning
- Kanban board unless they ask
- Technical jargon ("sub-agent," "routing," "skill loaded")
- Any indication there's more than one AI behind the interface

### Siri integration (for bed-bound users)
- macOS Shortcut: "Talk to SOOP" → `hermes -p soop chat --voice`
- Siri trigger: "Hey Siri, talk to SOOP"
- STT for input, TTS for response — fully hands-free
- One-shot mode: "Hey Siri, ask SOOP what's my battery level"

## Session Recording

Sessions go to SQLite (`state.db`) AND optionally JSON files (`~/.hermes/sessions/`).
JSON files are needed for browsing, `session_search`, and the daily research pipeline.

### Config

```yaml
sessions:
  auto_prune: false            # never auto-delete
  retention_days: 90           # keep 90 days
  write_json_snapshots: true   # write browsable JSON files (default: false)
  vacuum_after_prune: true
```

`write_json_snapshots: false` is the default. Flip to `true` on any machine
where agents need to read session files directly.

### Checking session health

```bash
# Central session count for today
ls ~/.hermes/sessions/session_$(date +%Y%m%d)*.json 2>/dev/null | wc -l
# SQLite DB size (contains ALL sessions regardless of JSON setting)
ls -lh ~/.hermes/state.db
```

### Active profile persistence

Hermes stores the last-used profile in `~/.hermes/active_profile` (a single
line with the profile name). When this file references a deleted profile,
every `hermes` command fails. Its absence causes profile-switching drift
when iTerm profiles or shell sessions set different contexts.

```bash
# Set a stable default
echo "seek" > ~/.hermes/active_profile
```

### Session fragmentation across profile DBs

Each Hermes profile has its OWN `state.db` at `~/.hermes/profiles/<name>/state.db`.
These are NOT shared. When you run `hermes -p builder chat`, the session goes
to builder's `state.db` — not the root `~/.hermes/state.db`. When you run
`hermes sessions list` (without `-p`), it reads the root DB, which may have
a different set of sessions.

This causes the "2-3 day gap" problem: sessions appear to vanish because
they went to a different profile's DB. The `hermes session list` shows
cron+kanban tasks from the root DB while user chats are in a profile DB.

**Check which DB is being read:**
```bash
hermes sessions stats     # compare session count to known totals
```

**Session counts by DB (as of 2026-05-25):**
| DB | Sessions | Notes |
|---|---|---|
| root (~/.hermes/state.db) | 407 | Default for bare `hermes` commands |
| seek | 352 | Profile-specific sessions |
| builder | 338+ merged | Kanban worker sessions |
| qa-eval | 317 | Eval review sessions |
| architect | 655 | Spec work |
| designer | 300 | Design work |

**Fix:** Merge missing sessions from root into profile DBs when a gap is
identified. Or set `active_profile` to a single consistent profile.

### 2-3 day session gap (May 22-24 2026)

The May 20 Hermes update changed kanban-worker session storage, causing a
fragmentation window where sessions appeared missing. The gap was caused by:
1. Kanban worker sessions writing to workspace dirs instead of profile DBs
2. `write_json_snapshots` being `false` (no JSON files for browsing)
3. Legacy per-profile JSON session dirs stopped receiving writes
4. Sessions were distributed across profile-specific state.dbs, not visible
   from the default `hermes sessions list`

Recovery: merge profile DBs into root, set `write_json_snapshots: true`.

## OpenViking Embedding (NVIDIA + OpenRouter)

The NVIDIA model `nvidia/llama-nemotron-embed-vl-1b-v2:free` via OpenRouter
does NOT support `encoding_format: "base64"`. The OpenAI Python client defaults
to base64 when no format is specified, so all embeddings fail with:
```
No embedding data received
```

**Fix — patch the OpenAI client inside the Docker container:**
```bash
docker exec openviking sed -i \
  's/encoding_format"\\] = "base64"/encoding_format"] = "float"/' \
  /app/.venv/lib/python3.13/site-packages/openai/resources/embeddings.py
docker restart openviking
```

The config change alone (`~/.openviking/ov.conf`) is not enough — the OpenAI
client version in the container defaults to base64 regardless of the model's
capabilities. The `:free` model on OpenRouter has generous rate limits,
resolving MiniMax embedding rate limit errors
(`MiniMax API error: rate limit exceeded(RPM)`).

Use the `OPENROUTER_EMBED_ONLY` key (cost-separated from chat).

## References

- `references/dad-homeops-design.md` — full design for Dad's HomeOps system (2 profiles, stealth deployment, gradual rollout)
- `references/dashboard-theming-examples.md` — SOOP theme + plugin reference (working YAML + JS)
- `references/ssh-deploy-pattern.md` — Scout deployment on z9t-hub (credential inheritance, common failures)
- `references/a2a-multi-card-discovery.md` — serving multi-agent card directory from a single A2A endpoint (custom Starlette routes, a2a-sdk version pinning)
- `references/helper-profile-pattern.md` — lightweight local profile that runs scripts and pushes results to a remote agent (noelhelp pattern, cron sync, script design)
- `references/mcp-server-setup.md` — pitfalls from setting up MCP servers: args formatting, interactive prompts, disabled-on-fail, PATH issues
- `references/kanban-wal-corruption-fix.md` — WAL journal mode corruption on kanban DB, patching hermes_state.py, dump-reload recovery\n- `references/qmd-local-search-setup.md` — installing qmd as a local knowledge base search engine, adding collections, MCP config, and pitfalls
- `templates/distribution.yaml` — starter distribution.yaml for new profile distributions
- `references/provider-balance-env-mismatches.md` — `check_balances.py` env var names vs actual profile .env keys (seek profile: OPENROUTER_CHAT, KIMI_API_KEY)
