# Pidge Workflow Pitfalls & Lessons (auth-dish Animator Profile)

## Observed CLI Issues & Fixes
- `pidge receive <id>` fails without `--by animator` → always use `pidge receive --by animator <msg_id>`
- `pidge send` fails with "invalid JSON in payload.json" when passing large Swift file directly → prefer simple markdown notes (`animation-notes-roundN.md`) as payload; use full absolute path for `--payload`
- `pidge complete` requires `--by animator --summary "..."` (and `--force` if already completed) → capture exact summary of polish performed
- Working directory matters for relative payloads → run pidge commands from pipeline dir (`/Users/max/Documents/Code/auth-dish-pipeline`) or use absolute paths everywhere
- `list --for animator --json` returns rich message list with state ("new" vs "complete"), artifacts, payload paths → parse newest "new" state message first
- After `receive`, payload and decoded files land in `~/.pidge/messages/<id>/` — use `read_file` on `decoded/payload.json` or `implementation-roundN.swift` immediately

## Recommended Animator Sequence (for cron/scheduled runs)
1. `pidge list --for animator --json` (from pipeline dir or with full PIDGE_ROOT)
2. Identify newest "new" handoff from swiftui
3. `pidge receive --by animator <id>`
4. `read_file` on payload + notes + SwiftUI code
5. Review for animation opportunities (logo retry states, toasts, footer, lists, sheets, reduced motion, button press, status transitions)
6. Write polished implementation-round17.swift (with embedded animation comments) + animation-notes-round17.md
7. `pidge send --from animator --to designer --kind handoff --summary "Round 17 polished: ..." --payload /absolute/path/to/animation-notes-round17.md` (repeat for swiftui review)
8. `pidge complete --by animator --summary "Completed Round 17 animation polish..." --force <id>`

## Integration with computer_use
- Prefer `terminal` tool for all pidge commands (more reliable, no stale indices).
- Reserve `computer_use` for driving the actual MenuBarExtra popover UI if visual verification needed.
- After any terminal command that might affect focus/UI, always re-capture with `mode="som", app="Terminal"` or relevant app before any click.
- Never use `raise_window=true`.

## Auth-dish Specific Animation Preferences
- Subtle native macOS springs (`.spring(response: 0.34, dampingFraction: 0.86)`, `.interactiveSpring`).
- Respect `UIAccessibility.isReduceMotionEnabled` or `@Environment(\.accessibilityReduceMotion)`.
- Button press scale feedback, logo retry (spinner → checkmark pop), status color transitions, toast move+scale, list row scale+opacity, footer selection spring.
- Embed full animation notes as comment block at top of polished Swift file for easy designer handoff.
- Output files always to `/Users/max/Documents/Code/auth-dish-pipeline/`.

These patterns prevent repeated CLI failures in future animator cron jobs. Update this reference when new pidge edge cases appear.

Added from May 2026 auth-dish round 16→17 handoff session.