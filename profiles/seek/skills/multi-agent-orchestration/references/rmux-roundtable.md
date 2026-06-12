# rmux Roundtable — Multi-Agent Split-Pane Design Sessions

## Overview

Launch 3 Hermes agents (designer, swiftui, animator) in rmux split panes with a live output pane. Each session gets a DNSdish hostname (`<name>.z`), a local HTTP server, and type-specific visual output. Supports web, backend, menubar, iOS, and generic work types.

## Install

```bash
brew install helvesec/rmux/rmux w3m
```

## Quick start

```bash
# Default web session
/Users/max/bin/roundtable

# Named sessions per type
/Users/max/bin/roundtable web bench         # http://bench.z:8090
/Users/max/bin/roundtable backend api       # http://api.z:8090
/Users/max/bin/roundtable menubar my-bar    # http://my-bar.z:8090
/Users/max/bin/roundtable ios my-app        # http://my-app.z:8090

# Scripting / multi-session
/Users/max/bin/roundtable --detach web bench
/Users/max/bin/roundtable --detach backend api

# Management
/Users/max/bin/roundtable list              # list running sessions
/Users/max/bin/roundtable kill bench        # kill + cleanup
/Users/max/bin/roundtable new web bench     # force fresh
```

## Layout

```
┌─────────────────────┬──────────────────────┐
│                     │     swiftui          │
│     designer        ├──────────────────────┤
│                     │     animator         │
│                     ├──────────────────────┤
│                     │  [output pane]       │
└─────────────────────┴──────────────────────┘
```

## Work types

| Type | Output pane | Agents told |
|------|------------|-------------|
| `web` | w3m browser at `<name>.z:8090` | Write to `~/code/design-output/<name>/index.html` |
| `backend` | tail -f on `build.log` | Write results to `logs/build.log`, tests to `logs/test.log` |
| `menubar` | Screenshot watcher + build log | Drop screenshots as `latest.png`, logs to `logs/build.log` |
| `ios` | Simulator screenshot + build watcher | Same as menubar |
| `generic` | Directory watcher | Write any files to output dir |

## DNSdish integration

Each session registers `<name>.z` → 127.0.0.1 in `/etc/hosts`, inside the DNSDish managed block if present:

```
# BEGIN DNSDISH MANAGED BLOCK
127.0.0.1   bench.z       # dnsdish:<UUID> Roundtable bench (web)
# END DNSDISH MANAGED BLOCK
```

DNS cache is flushed on registration. Requires sudo — skips gracefully if no passwordless sudo.

## Design output

```
~/code/design-output/
  bench/
    index.html          ← agents write here
  api/
    logs/
      build.log         ← agents write build output
      test.log          ← agents write test results
  my-bar/
    latest.png          ← agents drop screenshots
    logs/build.log
```

## rmux controls

| Key | Action |
|-----|--------|
| Ctrl+B arrows | Switch pane |
| Ctrl+B D | Detach (agents keep running) |
| Ctrl+B Z | Zoom pane fullscreen |
| Ctrl+B X | Close pane |
| Ctrl+B : setw synchronize-panes on | Broadcast to all panes |

Browser pane: press `R` to reload, `Q` to quit.

## Multi-session (swarm)

Launch multiple roundtables simultaneously — each is an independent rmux session:

```bash
# Detached mode for scripting
for name in architecture bench bar-deck deck-bench; do
    /Users/max/bin/roundtable --detach web "$name"
done

# Attach to any
/Users/max/bin/roundtable architecture
```

All sessions share port 8090 (the HTTP server binds 127.0.0.1, serves the first session's directory). For full isolation per session, set different ports.

## Swarm-suite four-table mapping

From `~/Documents/Code/swarm-suite/contracts/three-roundtable-swarmdeck-design-process.md`:

```
architecture   → Table 1: Architecture / contracts
bench          → Table 2: swarm-bench / web Workbench
bar-deck       → Table 3: swarm-bar + swarm-deck
deck-bench     → Table 4: controller feedback / guide / deck bench
```

Each table gets designer+swiftui+animator agents collaborating in real time with live output visible.

## Script location

`/Users/max/bin/roundtable` — full bash script with all types, DNSdish integration, `--detach` flag, and cleanup.

## Swarm-suite documentation

`/Users/max/Documents/Code/swarm-suite/ROUNDTABLE-TOOL.md` — comprehensive reference for swarm suite agents.

## Known issues

1. **w3m in detached mode**: w3m needs an interactive terminal. In `--detach` mode, the pane spawns but w3m doesn't render until you attach with `roundtable <name>`.
2. **Desktop/phone split**: Attempted dual-viewport (two w3m panes at different widths) but rmux has a horizontal-split-on-nested-pane bug on macOS. Single pane with resize is the workaround.
3. **Hosts entries need sudo**: The script uses `sudo -n` to check passwordless access. If sudo requires a password, hosts registration is skipped (non-fatal). Run with interactive terminal or configure passwordless sudo for `/etc/hosts` edits.
4. **Port 8090 conflicts**: Multiple web sessions share the same port. First session wins the HTTP server. For isolation, use different ports per session.
