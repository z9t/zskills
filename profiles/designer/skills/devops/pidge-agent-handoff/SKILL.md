---
name: pidge-agent-handoff
description: Use the local Pidge agent handoff system for inbox polling, claiming, decoding payloads, sending structured handoffs/reviews, and completing messages in scheduled agent jobs.
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [pidge, agent-handoff, scheduled-jobs, local-automation, auth-dish]
---

# Pidge Agent Handoff

Use this skill when a prompt says to communicate via Pidge, refers to a local agent handoff system, provides `PIDGE_ROOT`, or asks an agent to claim inbox messages and send outputs to another local agent.

## Core workflow

1. Check the inbox for the current agent.
2. If there are no new/actionable messages, report no work and stop.
3. Claim/receive the newest actionable message.
4. Read the decoded payload and any artifacts.
5. Do the requested work in the target workspace.
6. Write structured output payloads to durable files.
7. Send downstream handoffs/reviews with `pidge send`.
8. Complete the claimed message with `pidge complete`.
9. Re-check the inbox or final state if the job requires verification.

## Current CLI forms

The Pidge CLI requires explicit actor flags on receive and complete. If a prompt shows older shorthand, use the current forms instead:

```sh
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for swiftui --json
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive --by swiftui <msg_id>
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send --from swiftui --to animator --kind handoff --summary "Round N implementation: ..." --payload /path/to/payload.json
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send --from swiftui --to designer --kind review --summary "Review of designer Round N: ..." --payload /path/to/review.json
PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete --by swiftui --summary "..." <msg_id>
```

Adapt `--for`, `--by`, `--from`, and `--to` to the current agent names from the prompt.

## Payload conventions

- Prefer JSON payloads for inter-agent handoffs.
- Include absolute paths to code/artifacts written in the workspace.
- Include concise summaries, changes made, validation performed, deviations, and integration seams.
- Keep secrets out of payloads and summaries. Refer to Keychain/auth resolver seams, not raw values.

For auth-dish SwiftUI handoffs, send animator:
- SwiftUI implementation path and/or complete view code.
- Motion hooks/tokens, transitions, matched geometry IDs, and Reduce Motion behavior.
- What needs animation review.

Send designer:
- Wireframe/layout feedback.
- Missing states or component suggestions.
- Production concerns such as assets, localization, persistence, Keychain wiring, and settings integration.

## Verification and pitfalls

- `pidge receive <msg_id>` without `--by` fails on current CLI.
- `pidge complete <msg_id>` without `--by` and `--summary` fails on current CLI.
- After patching Swift prototype files, `xcrun swiftc -parse /path/to/file.swift` is a fast syntax validation before sending a handoff. It does not replace a full Xcode/SPM build.
- Avoid piping Pidge output directly into an interpreter such as `pidge ... | python3`; local security guards can flag it as a pipe-to-interpreter risk. If filtering is necessary, write JSON to a temporary file first or inspect the raw JSON output.

## References

- `references/auth-dish-round18.md` — session-derived example of handling an animator review, applying a SwiftUI motion tweak, validating, sending follow-ups, and completing the message.
