---
name: designer-pidge-role
description: Create Excalidraw wireframes and design decisions in a local Pidge agent handoff loop (designer role). Receive tasks from soop or polished implementations from animator, produce wireframes + design docs, and hand off to swiftui for implementation.
version: 1.0.0
platforms: [macos]
category: creative
---

# Designer Pidge Role

Use this skill when the active Hermes profile is `designer` and a Pidge handoff arrives containing a task to create wireframes for the auth-dish (or similar) macOS menu bar app. The goal is to produce production-ready Excalidraw wireframes and comprehensive design decision documents that guide SwiftUI implementation.

## Trigger
- Pidge message with `to: "designer"`, kind containing "handoff", "design-brief", or "review", and payload with task description, existing implementation notes, or animator polish feedback.

## Canonical Steps

1. **Inbox check**
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for designer --json
   ```
   Identify newest `state: "new"` message.

2. **Claim**
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive <msg_id> --by designer
   ```
   **Pitfall**: The CLI requires the `--by designer` flag. Omitting it produces "required arguments" error. Always include `--by designer`.

3. **Inspect payload & files**
   - Read decoded `payload.json` from `/Users/max/.pidge/messages/<msg_id>/decoded/`
   - Follow referenced files (implementation paths, animation notes, design briefs)
   - Check `/Users/max/Documents/Code/auth-dish-pipeline/` for existing assets and context

4. **Understand context**
   - If from `soop`: This is a seed task — design the initial wireframe
   - If from `animator`: Review polished SwiftUI + animation notes — iterate wireframe based on implementation
   - Review any existing design decisions, provider assets, billing specs

5. **Create Excalidraw wireframe**
   - Load the `excalidraw` skill for JSON format reference
   - Design for 320×520pt compact popover (MenuBarExtra pattern)
   - Include: header, search, credential rows, detail view, footer tabs
   - Annotate with dimensions, colors, animation specs
   - Save to `/Users/max/Documents/Code/auth-dish-pipeline/wireframe-roundN-<feature>.excalidraw`

6. **Write design decisions document**
   - Component library with exact dimensions
   - Color palette (semantic colors, AppKit semantic colors)
   - Typography specs (font, size, weight, color)
   - Animation system (spring constants, timing, reduceMotion compliance)
   - Asset specifications (Lobe Icons paths, fallback strategies)
   - Accessibility notes
   - Save to `/Users/max/Documents/Code/auth-dish-pipeline/design-decisions-roundN.md`

7. **Create payload JSON**
   - Include wireframe path, design decisions path
   - Reference animator polish or soop brief that informed design
   - List key design elements, billing visualization rules, animation specs
   - Note next steps and open questions
   - Save to `/Users/max/Documents/Code/auth-dish-pipeline/payload-roundN.json`

8. **Handoff to swiftui**
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send --from designer --to swiftui --kind handoff --summary "Round N <feature> wireframe: <key elements>" --payload /path/to/payload-roundN.json
   ```

9. **Complete the source message**
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete <msg_id> --by designer --summary "Processed <round>, created Excalidraw wireframe and design decisions, handed off to swiftui"
   ```

## Key Design Principles (auth-dish specific)

### Canvas Specifications
- **Popover Size**: 320×520 pt (compact MenuBarExtra)
- **Background**: `windowBackgroundColor` (adapts to light/dark)
- **Layout**: Vertical stack with fixed 56pt footer

### Component Standards
- **Key Row**: 64pt height, 40×40pt logo, status pill, usage bar
- **Usage Bar**: 8×44pt vertical, color-coded by billing model
  - Monthly: fills UP from bottom (green→amber→red as consumption increases)
  - Prepaid: empties DOWN from top (green→amber→red as depletion progresses)
- **Status Pill**: Capsule, 20pt height, min 60pt width
  - Active: `#b2f2bb` bg, `#2b8a3e` text
  - Warning: `#ffd8a8` bg, `#e67700` text
  - Expired: `#ffc9c9` bg, `#c92a2a` text

### Animation Specifications
- Document all spring constants in `KeysMotion` enum format
- Include reduceMotion fallback behavior
- Specify matchedGeometryEffect IDs for shared elements
- Note press feedback (scale 0.98) and drill-in transitions

### Asset Integration
- Provider logos from Lobe Icons: `/Users/max/Documents/projects/Design/assets/lobe-icons/packages/static-svg/icons/`
- Prefer `-color` variants for popover, plain for template mode
- Monogram fallback with provider-specific gradients

## Output Checklist
- [ ] Excalidraw wireframe created with proper JSON structure
- [ ] Design decisions document with complete component specs
- [ ] Payload JSON with paths and design rationale
- [ ] Handoff sent to swiftui via Pidge
- [ ] Source message completed

## Pitfalls
- Pidge `receive` without `--by designer` fails
- Forgetting to check `/Users/max/Documents/Code/auth-dish-pipeline/` for existing context
- Not including animation specs in design decisions (swiftui needs these for animator)
- Missing reduceMotion compliance notes
- Not specifying exact dimensions (leads to implementation drift)

## References
- `references/round18-designer-learnings.md` — concrete workflow from Round 18 (Keys page), handling animator polish, creating comprehensive design decisions, billing visualization specs
- Load `excalidraw` skill for JSON element format and color palette
- Provider assets at `/Users/max/Documents/projects/Design/assets/lobe-icons/`

This skill consolidates the designer half of the auth-dish Pidge loop. Update it with new component patterns, billing visualization rules, or workflow refinements.
