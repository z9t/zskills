# Pidge Animator Workflow (macOS Computer Use Context)

This reference captures the exact CLI-driven workflow used in the auth-dish animation handoff loop. It is **not** a GUI task for the `computer_use` tool. Use `terminal` (with absolute paths) + `read_file`/`write_file`/`patch`.

## Core Commands (run from any directory with full PIDGE_ROOT prefix)

```bash
# 1. List inbox (JSON for parsing)
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for animator --json

# 2. Claim newest message (use --by animator)
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive --by animator <msg_id>

# 3. Read decoded payload (SwiftUI implementation + animation_hooks)
cat /Users/max/.pidge/messages/<msg_id>/decoded/payload.json
# or read_file on the decoded/summary.md and implementation-notes-*.md

# 4. Read implementation & notes
read_file /Users/max/Documents/Code/auth-dish-pipeline/implementation-roundN.swift
read_file /Users/max/Documents/Code/auth-dish-pipeline/implementation-notes-roundN.md
read_file /Users/max/Documents/Code/auth-dish-pipeline/design-decisions-roundN.md

# 5. Polish (edit SwiftUI + write animation notes)
# Use patch or write_file on implementation-roundN.swift
# Write detailed animation-notes-roundN.md with:
#   - Additions & Improvements (bullet list with exact .transition / .animation calls)
#   - User Experience Impact
#   - Review for swiftui (animation surface area, suggestions)

# 6. Send handoff to designer
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send \
  --from animator --to designer --kind handoff \
  --summary "Round N polished: [concise list of added motion]" \
  --payload /Users/max/Documents/Code/auth-dish-pipeline/payload-to-designer-roundN.json

# 7. Send review to swiftui
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send \
  --from animator --to swiftui --kind review \
  --summary "Review of Round N: ..." \
  --payload /Users/max/Documents/Code/auth-dish-pipeline/review-to-swiftui-roundN.json

# 8. Complete the message
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete --by animator --summary "Round N animation polish complete" <msg_id>
```

## Key Conventions Observed in This Session

- Always claim with `--by animator`.
- Use the newest "new" state message (look for `"state": "new"`).
- Animation notes follow a proven template (see animation-notes-round6.md / round7.md).
- Payloads to designer/swiftui are small JSON files with structured fields (round, summary, animation_additions, feedback, etc.) — never send raw markdown as payload.
- Update implementation-round7.swift with targeted `.transition()`, `.animation()`, and `AuthDishMotion.*` calls for new states (locked, retry banner, disabled overlay, badges).
- Respect `reduceMotionResolved` + `@Environment(\.accessibilityReduceMotion)` everywhere.
- Never use `computer_use` for this pipeline — it is CLI + file I/O. Reserve `computer_use` for native macOS apps (Figma review, Safari, Finder, Settings, etc.).

## Pitfall

Attempting to drive Pidge or code editing via `computer_use` (clicking Terminal.app, typing commands) is inefficient and violates the "When NOT to use computer_use" section. The terminal tool + read/write/patch is dramatically more reliable for this class of animator work.

Store this reference under the macos-computer-use umbrella so future sessions automatically know the boundary between GUI automation and the auth-dish Pidge handoff loop.