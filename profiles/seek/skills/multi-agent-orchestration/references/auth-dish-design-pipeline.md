# auth-dish Design Pipeline — Session Reference

Built 2026-05-25. Three Hermes profiles collaborating on wireframing the auth-dish macOS menu bar credential app.

## Profiles

| Profile | Model | Role | SOUL.md |
|---------|-------|------|---------|
| `designer` | kimi-k2.5 | Top-level Excalidraw wireframes | `~/.hermes/profiles/designer/SOUL.md` |
| `swiftui` | gpt-5.5 | Translate wireframes → SwiftUI code | `~/.hermes/profiles/swiftui/SOUL.md` |
| `animator` | grok-4.20 | SwiftUI animation/polish | `~/.hermes/profiles/animator/SOUL.md` |

## Agent Cards

Created at `~/.hermes/agent_cards/`:
- `designer.json` — "auth-dish design team. Wireframes, layout, component hierarchy. Excalidraw JSON. Kimi K2.5."
- `swiftui.json` — "iOS/macOS SwiftUI implementer. Translates wireframes into compilable native Apple UI code. HIG, MenuBarExtra, popovers, credential UIs. GPT-5.5."
- `animator.json` — "auth-dish animation team. SwiftUI animation, transitions, spring physics, gesture feedback for macOS credential app. Grok 4.20."

## Pipeline directory

```
/Users/max/Documents/Code/auth-dish-pipeline/
├── for-designer/       # Pidge messages go here (also global seed state)
├── for-swiftui/        # Wireframe handoffs
├── for-animator/       # SwiftUI implementation handoffs
├── reviews/            # Review handoffs (secondary inbox)
```

## Round 1 artifacts

| File | Size | Producer |
|------|------|----------|
| `wireframe-round-1.json` | 35 KB | designer — Excalidraw, 102 elements |
| `implementation-round-1.txt` | 17 KB | swiftui — SwiftUI MenuBarExtra, native components |
| `notes-round-1.txt` | 4.5 KB | swiftui — implementation decisions |
| `polished-round-1.txt` | 8.9 KB | animator — animations added |
| `animation-notes-round-1.txt` | 2.2 KB | animator — animation choices |

## Pidge message flow

```
soop → designer (seed)                       — complete
designer → swiftui (wireframe handoff)       — complete
swiftui → animator (implementation handoff)  — complete
swiftui → designer (wireframe review)        — new (round 2 input)
animator → designer (polished handoff)       — new (round 2 input)
animator → swiftui (animation review)        — new
```

## Running each agent

```bash
# Start gateways
hermes -p designer gateway start
hermes -p swiftui gateway start
hermes -p animator gateway start

# Run manually (one-shot)
hermes -p designer chat -q "Load excalidraw. Check Pidge inbox, process, hand off."

# Or via cron (every 15 min)
# Jobs registered under seek profile, dispatched by seek gateway
```

## Key learnings

1. Pidge `--payload` must be valid JSON — wrap text in a JSON envelope.
2. AgentCards at `~/.hermes/agent_cards/` are read by the A2A system but must be manually created.
3. Each profile's gateway must run independently: `hermes -p <name> gateway start`.
