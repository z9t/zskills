# auth-dish Pidge Handoff Workflow (animator profile)

This file captures the exact sequence and lessons from the Round 9 handoff session (May 2026) for the auth-dish macOS menu bar credential app.

## Context
- Profile: animator (runs as cron)
- Task: Receive SwiftUI implementation from swiftui agent, review for animation opportunities (list transitions, popover, button feedback, status colors, loading shimmer, error shake, springs, matchedGeometry, prefersReducedMotion), polish code + write animation notes, send handoffs back to designer/swiftui, complete message.
- Output dir: /Users/max/Documents/Code/auth-dish-pipeline/
- Pidge root: /Users/max/.pidge
- Binary: /Users/max/Documents/Code/pidge/pidge

## Canonical Sequence (must execute fully)

1. `pidge list --for animator --json` (discover newest "new" handoff)
2. `pidge receive --by animator <msg_id>` (claims + decodes to decoded/payload.json + implementation-roundN.swift + notes)
3. `read_file` on:
   - decoded/payload.json
   - implementation-roundN.swift (full)
   - implementation-notes-roundN.md
4. Review SwiftUI for animation surface (hooks array in payload is authoritative)
5. Polish:
   - Tune AuthDishMotion springs (e.g. surfaceSpring response 0.38/damping 0.88, add warningSpring)
   - Extend transitions (add .scale to insertion, use .transition on empty states/timeline)
   - matchedGeometry (preserve and leverage footer-usage-icon)
   - Progress bar (pulse on threshold cross)
   - Timeline (convert offset/opacity to proper .transition + per-item animation)
   - Footer (extend SquishButtonStyle with symbolEffect, header pulse on refresh)
   - Empty states (scale+opacity transition)
   - Full @Environment(.accessibilityReduceMotion) gating everywhere
6. Write polished implementation-roundN-polished.swift (copy + edits)
7. Write animation-notes-roundN.md (structured: Additions & Improvements, UX Impact, Review for swiftui with suggestions)
8. `pidge send --from animator --to designer ...` (handoff with polished notes/code)
9. `pidge send --from animator --to swiftui --kind review ...`
10. `pidge complete --by animator --summary "..." <msg_id>`

## Lessons / Pitfalls
- `receive` **requires** `--by animator` (or equivalent); missing it fails.
- Always read full implementation file (use offset/limit if >500 lines).
- animation_hooks in payload + AuthDishMotion enum are the primary hooks — do not guess.
- For cron/animator profile: final response is the report itself. No send_message. Use [SILENT] only if truly nothing new.
- Prefer `write_file` + `patch` over manual terminal edits for polished.swift.
- ReduceMotion must gate **all** motion (springs, transitions, pulses, haptics, scales, staggers, matchedGeometry if it moves).
- matchedGeometry + surfaceTransition + SquishButtonStyle form the core native motion language for this app — preserve and extend them.
- When polishing, add at least one new delightful micro-interaction per major component (e.g. header pulse, threshold pulse on progress, improved stagger timing).

## Example animation-notes-round9.md structure
See the file written in the session for exact headings and depth. Keep UX Impact focused on user delight and native feel. Review for swiftui should praise structure while offering 2-3 concrete future suggestions.

Load this reference when starting any auth-dish animator handoff to ensure consistency with established motion language and Pidge workflow.

Last updated: 2026-05-25 (Round 9 session)