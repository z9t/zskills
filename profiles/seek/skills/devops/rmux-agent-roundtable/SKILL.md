---
name: rmux-agent-roundtable
description: Launch multi-agent design roundtables with rmux — split-pane Hermes sessions with live output panes, DNSdish hostnames, and per-type visual feedback. Use when the user wants to run multiple Hermes agents side by side in a terminal, needs a design roundtable, or mentions rmux/cmux multi-agent sessions.
---

# rmux Agent Roundtable

Launch multi-agent sessions in rmux (tmux-compatible terminal multiplexer) with live output panes and DNSdish-powered hostnames.

## Prerequisites

```bash
brew install helvesec/rmux/rmux w3m
```

## Tool path

`~/bin/roundtable` — single command with 5 work types:

```sh
roundtable web my-site        # 5 panes: designer, swiftui, animator, desktop w3m, phone w3m
roundtable backend my-api     # 4 panes: log tail in output pane
roundtable menubar my-bar     # 4 panes: screenshot + build watcher
roundtable ios my-app         # 4 panes: build log + simulator watcher
roundtable generic my-thing   # 4 panes: directory watcher
```

## Layout (web type — 5 panes)

```
┌─────────────────────┬──────────────────────┐
│                     │     swiftui          │
│     designer        ├──────────────────────┤
│                     │     animator         │
│                     ├──────────┬───────────┤
│                     │ desktop  │  phone    │
│                     │  (w3m)   │  (w3m)    │
└─────────────────────┴──────────┴───────────┘
```

Non-web types get 4 panes (single output pane instead of dual browser).

## Commands

```sh
roundtable [type] [name]          # create or attach (default: web design)
roundtable --detach [type] [name] # create without attaching (for scripting)
roundtable new [type] [name]      # force-create fresh session
roundtable kill [name]            # kill session + cleanup
roundtable list                   # list running sessions
```

## DNSdish integration

Each session gets `<name>.z` → `127.0.0.1` registered in `/etc/hosts` (inside DNSDish managed block if present). Requires sudo for first run. Skips gracefully without sudo.

```sh
# After registration:
roundtable web landing → http://landing.z:8090
```

## Per-session isolation

```
~/code/design-output/
  landing/
    index.html
    logs/          # for backend/menubar/ios types
  auth-flow/
    index.html
```

Each session gets its own directory. Web type auto-starts a Python HTTP server on `:8090`.

## rmux controls (tmux-compatible)

| Key | Action |
|-----|--------|
| Ctrl+B arrows | Switch pane |
| Ctrl+B D | Detach (agents keep running) |
| Ctrl+B Z | Zoom pane fullscreen |
| Ctrl+B X | Close pane |
| R (in w3m pane) | Reload browser |
| Q (in w3m pane) | Quit browser (auto-retries) |

## Multi-session (swarm)

Launch multiple roundtables from separate terminals:

```sh
roundtable web bench          # http://bench.z:8090
roundtable backend api        # http://api.z:8090
roundtable menubar swift-bar  # http://swift-bar.z:8090
roundtable ios companion      # http://companion.z:8090
```

## Agent context seeding

On launch, each agent pane receives a startup message with:
- Session name and type
- Design URL (`http://<name>.z:8090`)
- Output directory path
- What the visual pane shows

## Web dual-viewport creation order (critical)

The 5-pane web layout requires a specific pane creation order and timing to avoid rmux horizontal split bugs:

1. `new-session` → designer (pane 0)
2. `split-window -h` on 0 → right column (pane 1, swiftui placeholder)
3. `split-window -v -l 16` on 1 → swiftui top (8 rows), animator area bottom (16 rows → pane 2)
4. `split-window -v -l 8` on 2 → animator top (8 rows), browser area bottom (8 rows → pane 3)
5. `sleep 2` — **critical timing fix**
6. `split-window -h -l 20` on 3 → desktop left (19 cols → pane 3), phone right (20 cols → pane 4)

The 2-second delay is required because rmux refuses horizontal splits on freshly-created nested panes without it. Use `-l` (absolute cells) not `-p` (percentage) — `-p` is not supported in rmux.

## Browser panes

w3m panes use a bash retry loop because w3m exits immediately without a terminal (detached mode):

```bash
bash -c 'echo "Desktop ── (R=reload Q=quit)"; while true; do w3m -o auto_image=TRUE "URL" 2>/dev/null; sleep 1; done'
```

## HTTP server

Python `http.server` on port `:8090`, bound to `127.0.0.1`. Auto-starts if not already running. Multiple sessions share the same server.

## Pitfalls

1. **rmux horizontal split on nested panes fails without delay.** Always `sleep 2` before horizontal split on a pane that was just created by a vertical split. Without the delay, rmux returns exit 0 but no pane is created.

2. **`-p` (percentage) flag doesn't work in rmux.** Use `-l <cells>` for sizing. `-l` on horizontal split gives the NEW pane the specified cell count; the original pane keeps the rest.

3. **w3m needs a terminal.** In detached mode, w3m exits immediately. Always wrap in a `while true` retry loop so it works when the user attaches.

4. **rmux pane target format.** Window name references (e.g. `agents.2`) work for the first few panes but may fail for later splits. Use numeric window index (e.g. `0.2`) for splits beyond pane 1.

5. **`sudo` requires tty.** Hosts registration skips if no sudo passwordless access. Test with `sudo -n true` before attempting sudo operations.

6. **Port 8090 conflict.** Only one HTTP server per port. Multiple roundtables share the same server. Kill with `pkill -f "python3.*http.server.*8090"`.

7. **`~` resolves to Hermes profile home in agent context.** Always use absolute paths (`/Users/max/...`) in scripts run from within an agent session.
