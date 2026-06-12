# Roundtable tool for Swarm Suite

Tool path: `~/bin/roundtable` | Deps: `brew install helvesec/rmux/rmux w3m`

## What it is

A named multi-agent design session that launches 3 Hermes agents (designer, swiftui, animator) in split panes plus live output panes showing their work. Each session gets a DNSdish hostname (`<name>.z`) with a local HTTP server.

## Layout

All types use a 4-pane base. Web roundtables get a 5th pane — the browser area splits into desktop (left) + phone (right).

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

Web: dual w3m browser panes (press `R` to reload). Backend: tail -f on logs. Menubar/iOS: screenshot + build watcher. Generic: directory watcher.

## Usage

```sh
roundtable [type] [name]          # create or attach
roundtable --detach [type] [name] # create without attaching (swarm scripting)
roundtable new [type] [name]      # force fresh
roundtable kill [name]            # kill + cleanup
roundtable list                   # list running
```

## Multi-session (swarm)

```sh
roundtable --detach web bench          # http://bench.z:8090
roundtable --detach backend api         # http://api.z:8090
roundtable --detach menubar swift-bar   # http://swift-bar.z:8090
roundtable --detach ios companion       # http://companion.z:8090
```

## Per-session output

```
~/code/design-output/
  bench/index.html
  api/logs/{build,test}.log
  swift-bar/latest.png + logs/
  companion/latest.png + logs/
```

## Integration with swarm-suite four-roundtable process

Map to the four tables from `contracts/three-roundtable-swarmdeck-design-process.md`:

```
roundtable backend architecture   → Table 1: Architecture / contracts (log tail)
roundtable web bench              → Table 2: swarm-bench / web Workbench (dual w3m)
roundtable menubar bar-deck       → Table 3: swarm-bar + swarm-deck (screenshot watcher)
roundtable web deck-bench         → Table 4: controller feedback / guide (dual w3m)
```

Full swarm launch (one terminal per table):

```sh
roundtable backend architecture   # Table 1: http://architecture.z:8090
roundtable web bench              # Table 2: http://bench.z:8090
roundtable menubar bar-deck       # Table 3: http://bar-deck.z:8090
roundtable web deck-bench         # Table 4: http://deck-bench.z:8090
```

## Controls

| Key | Action |
|-----|--------|
| Ctrl+B arrows | Switch pane |
| Ctrl+B D | Detach (agents keep running) |
| Ctrl+B Z | Zoom pane fullscreen |
| R (w3m) | Reload browser |
| Q (w3m) | Quit (auto-retries) |
