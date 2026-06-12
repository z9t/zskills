# auth-dish Design Pipeline — Worked Example

Real-world Pidge relay pipeline between three Hermes profiles:
designer (kimi-k2.5), swiftui (gpt-5.5), animator (grok-4.20).

## What was built

A macOS menu bar credential app for auth-dish. Three agents iterated
autonomously through 11+ rounds of design, producing Excalidraw wireframes,
compilable SwiftUI code, and animation specs.

## Profiles

| Profile | Model | Role | Skills |
|---------|-------|------|--------|
| designer | kimi-k2.5 | Wireframes, layout | excalidraw, sketch |
| swiftui | gpt-5.5 | Native SwiftUI implementation | macos-menu-bar-app-dev, macos-computer-use |
| animator | grok-4.20 | Animation, polish, transitions | macos-menu-bar-app-dev, macos-computer-use |

## Handoff chain

```
soop → designer (seed)
designer → swiftui (wireframe as Pidge payload)
  + designer ← swiftui (review)
swiftui → animator (implementation as Pidge payload + attachment)
  + swiftui ← animator (review)
animator → designer (polished code + animation notes as Pidge payload)
  → loop restarts
```

## Round evolution

Rounds 1-3: Foundation, wireframe, SwiftUI popover, basic animations
Rounds 4-6: Production concerns, NSStatusItem, keyboard nav, drill-in views
Rounds 7-8: Edge states, toast queues, auto-lock, NSSavePanel export
Rounds 9-11: Usage/Quota view, Material Symbols Rounded chosen, @Observable architecture, 5-icon footer

The team cross-pollinated: swiftui integrated animator's motion spec before
animator saw the round 2 code. By round 8 the agents were autonomously
suggesting next-step directions to each other.

## Human-in-the-loop (optional)

When the team needed icon options, a design brief was injected as a Pidge
message. The team chose and the system generated icons on-demand using the
`emoji-menubar-icon` skill (Noto Emoji B&W) and Material Symbols SVGs.

## Token cost

Pidge handoffs kept token cost low: a 35KB Excalidraw wireframe traveled as
a JSON payload. The Pidge `context_hint` field was left blank — all context
lived in the payload itself.

## Files

Pipeline directory: ~/Documents/Code/auth-dish-pipeline/
Pidge root: ~/.pidge/
Agent cards: ~/.hermes/agent_cards/designer.json, swiftui.json, animator.json
