# Pidge CLI Workflow for Animator (macOS Computer Use context)

## Overview
Pidge is a local agent handoff system (PIDGE_ROOT=/Users/max/.pidge, exe=/Users/max/Documents/Code/pidge/pidge) used in the auth-dish design team pipeline. Animator receives SwiftUI implementations from swiftui, reviews for animation opportunities, polishes with native macOS motion (springs, transitions, matchedGeometry, Reduce Motion compliance, haptics, stagger, shimmer), writes polished code + notes to ~/Documents/Code/auth-dish-pipeline/, sends handoffs back to designer/swiftui, and completes the message.

## Canonical Sequence (from profile)
1. List inbox: `PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for animator --json`
2. Claim newest: `... pidge receive <msg_id> --by animator`
3. Read payload.json + linked Swift file + implementation-notes-*.md
4. Review for animation surface (list transitions, popover, button feedback, status colors, loading shimmer/pulse, error shake, matchedGeometry, springs).
5. Polish: add/refine AuthDishMotion enum, transitions, button styles with interactiveSpring + haptics, stagger in lists, matchedGeometry (footer, toast from copy), shimmering() modifier. Respect prefersReducedMotion everywhere.
6. Write polished Swift + animation-notes-roundN.md to pipeline dir (use write_file or patch).
7. Send to designer: `pidge send --from animator --to designer --kind handoff --summary "Round N polished: [list additions]" --payload /path/to/polished.swift` (or notes.md if JSON fails).
8. Send review to swiftui: `pidge send --from animator --to swiftui --kind review --summary "Review of implementation Round N: [feedback on animation-friendliness]" --payload /path/to/notes.md`
9. Complete: `pidge complete <msg_id> --by animator --summary "Round N animation polish complete: [key changes]"`

## Pitfalls & Fixes (from recent session)
- receive often requires `--by animator` (missing arg → usage error).
- send with complex .swift payload can produce "invalid JSON" (even if not JSON). Prefer --payload pointing to markdown animation notes when possible; keep summaries concise.
- Always capture Pidge output; re-run corrected command immediately.
- Use absolute paths for --payload.
- After any pidge action that changes UI/state, re-capture with computer_use if continuing GUI work.
- Complete message only after successful sends (use --summary that captures what was animated).
- For cron/scheduled runs: if no new messages, output exactly "[SILENT]"; deliver polished artifacts to pipeline/ dir.

## Example Commands (tested in session)
- List: `PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for animator --json`
- Receive: `... pidge receive msg_XXXX --by animator`
- Complete: `... pidge complete msg_XXXX --by animator --summary "Round 12 animation polish complete: refined springs, staggered lists, matchedGeometry toast/copy, tuned lock/timeout, button haptics, shimmer modifier."`

## Animation Priorities for auth-dish (menu bar credential app)
- Subtle native springs (.spring, .interactiveSpring).
- matchedGeometryEffect for shared transitions (footer indicator, action-to-toast).
- .transition(.move, .opacity, .scale) + stagger for lists/panels.
- Button press feedback + haptics.
- Status color transitions, loading shimmer/pulse, error shake.
- Always gate scale/fade/pulse behind Reduce Motion.
- Empty/loading/lock/timeout states matter most.

Store polished files in /Users/max/Documents/Code/auth-dish-pipeline/ for designer pickup. This reference prevents repeating CLI flag or payload errors in future rounds.