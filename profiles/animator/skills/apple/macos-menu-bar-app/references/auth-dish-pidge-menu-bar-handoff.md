# auth-dish Pidge menu bar handoff pattern

Use this reference when acting as the SwiftUI implementer in the auth-dish design pipeline.

## Trigger

A Pidge inbox message for `swiftui` contains a designer Excalidraw wireframe or animator review for auth-dish, a macOS menu bar credential app.

## Workflow

1. Check inbox:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for swiftui --json
   ```
2. If no `state: new` work exists, report no work or `[SILENT]` if the scheduled job explicitly requests silence.
3. Claim/read the newest relevant message. Current Pidge requires `--by`:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive <msg_id> --by swiftui
   ```
4. Parse payload paths and any Excalidraw wireframe. Extract dimensions, text labels, footer buttons, states, animation specs, accessibility requirements, and file paths.
5. Implement native macOS SwiftUI:
   - `MenuBarExtra(...).menuBarExtraStyle(.window)` for the popover shell.
   - `@Observable @MainActor` model, `@State` owner, `@Bindable` child access.
   - Semantic AppKit colors via `Color(nsColor:)`.
   - SF Symbols unless design mandates bundled assets.
   - `Button` for clickable rows; avoid bare `onTapGesture` for accessibility.
   - Reduce Motion gates for shimmer, pulses, row transitions, progress bars, and popover entry.
6. Write files under `/Users/max/Documents/Code/auth-dish-pipeline/`:
   - `implementation-roundN.swift`
   - `implementation-notes-roundN.md`
   - `animator-handoff-roundN.json`
   - `designer-review-roundN.json`
7. Verify Swift syntax/typechecking when possible:
   ```bash
   xcrun swiftc -parse-as-library -typecheck /Users/max/Documents/Code/auth-dish-pipeline/implementation-roundN.swift
   ```
8. Send outputs:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send --from swiftui --to animator --kind handoff --summary "Round N implementation: <what changed>" --payload /path/to/animator-handoff-roundN.json
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge send --from swiftui --to designer --kind review --summary "Review of designer Round N: <feedback>" --payload /path/to/designer-review-roundN.json
   ```
9. Complete claimed messages. Current Pidge requires `--by` and `--summary`:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete <msg_id> --by swiftui --summary "<completion summary>" --payload /path/to/relevant-output.json
   ```

## Payload contents

Animator handoff JSON should include:
- complete SwiftUI code or a code path plus SHA when large
- implementation notes
- typecheck result
- animation hooks and remaining animation-review questions

Designer review JSON should include:
- what was implemented
- deviations from the wireframe/spec
- layout or localization risks
- missing production states
- accessibility feedback

## Lessons from Round 11

- A missing narrow skill such as `macos-menu-bar-app-dev` should be replaced by this class-level menu bar workflow, not a one-off task skill.
- Pidge command examples may drift; if `receive` or `complete` errors, run the same command with required `--by swiftui` and a completion `--summary`.
- Do not pipe Pidge JSON directly into an interpreter in shell commands. Save or inspect JSON first, or use safe tool-side parsing, to avoid pipe-to-interpreter security blocks.
- Keep credential copy actions as non-secret prototype toasts until Keychain-backed copy is explicitly in scope.
- Animator reviews often arrive as `kind: review` but contain actionable implementation refinements. Treat the newest relevant SwiftUI inbox item as work even if it is not a designer handoff.
