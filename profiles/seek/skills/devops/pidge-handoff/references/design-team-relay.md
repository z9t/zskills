# Design Team Relay — Worked Example

Three Hermes profiles (designer, swiftui, animator) iterating autonomously through Pidge handoffs.

## Profile Setup

Each profile needs:
- Config with model, toolsets, skills dirs
- SOUL.md defining their role and the Pidge workflow
- A2A agent card at `~/.hermes/agent_cards/<name>.json`
- Gateway running for cron dispatch

## SOUL.md Examples

### designer
```
# designer — auth-dish Wireframe Architect
## Pipeline Protocol
Read from `for-designer/` (Pidge inbox), write to `for-swiftui/`.
Produce Excalidraw JSON wireframes. Send to swiftui via Pidge.
Review feedback from both swiftui and animator before revising.
```

### swiftui
```
# swiftui — auth-dish UI Implementer
Read wireframes from designer's Pidge output.
Implement as native macOS SwiftUI code. Send to animator via Pidge.
Send review back to designer with implementation feedback.
```

### animator
```
# animator — auth-dish UI Animator
Read SwiftUI implementation from swiftui.
Add animation polish. Send polished output back to designer.
Send review to swiftui. Completes the loop.
```

## Cron Job Setup

Three cron jobs, each every 15 minutes, each under its own profile:

```bash
hermes cron create --profile designer --schedule "every 15m" \
  --prompt "Check Pidge inbox for designer. If new messages, receive newest, produce wireframe, send to swiftui, complete. If empty, stop." \
  --skills excalidraw,sketch \
  --workdir /path/to/pipeline/

hermes cron create --profile swiftui --schedule "every 15m" \
  --prompt "Check Pidge inbox for swiftui. If new messages, receive newest, implement SwiftUI, send to animator, review designer, complete. If empty, stop." \
  --skills macos-menu-bar-app-dev,macos-computer-use \
  --workdir /path/to/pipeline/

hermes cron create --profile animator --schedule "every 15m" \
  --prompt "Check Pidge inbox for animator. If new, receive, polish animations, send back to designer, review swiftui, complete. If empty, stop." \
  --skills macos-menu-bar-app-dev,macos-computer-use \
  --workdir /path/to/pipeline/
```

## Gateway Requirements

All three profile gateways must be running:

```bash
hermes -p designer gateway start
hermes -p swiftui gateway start
hermes -p animator gateway start
```

The creating profile's gateway must also be running for cron dispatch.

## Seeding the Loop

Send first message to the designer's inbox:

```bash
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from soop \
  --to designer \
  --kind handoff \
  --summary "Seed: design top-level wireframe" \
  --payload seed-payload.json
```

The `seed-payload.json` should follow the `pidge.handoff.v1` schema:
```json
{
  "schema": "pidge.handoff.v1",
  "task": "Design the top-level wireframe for...",
  "current_state": "No artifacts exist.",
  "next_steps": ["Design concept", "Layout structure"],
  "relevant_paths": ["/path/to/project/"],
  "constraints": ["macOS native", "Clean"]
}
```

## Observed Behaviour

### Round 1-3: Foundation
- Designer produces wireframe (Excalidraw JSON)
- SwiftUI implements as native code
- Animator adds spring transitions, loading states

### Round 4-6: Refinement  
- SwiftUI integrates animator's motion spec proactively
- Designer iterates based on peer reviews from both teammates
- Architecture decisions emerge (matchedGeometryEffect, spring constants)

### Round 7-11: Production
- NSStatusItem menus, keyboard navigation, haptics
- Edge states (menubar recovery, launch-at-login failure)
- Icon system chosen (Material Symbols Rounded)
- Architecture evolves (@StateObject → @Observable)
- Usage/Quota view added

### Cross-pollination
- By round 2, swiftui was integrating animator's motion spec before the animator reviewed the code
- By round 8, the team was suggesting their own next focus areas
- The loop rate is ~1 full cycle per 45 minutes (3 agents × 15 min ticks)
