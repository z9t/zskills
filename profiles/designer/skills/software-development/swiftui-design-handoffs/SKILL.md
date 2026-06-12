---
name: swiftui-design-handoffs
description: Implement native SwiftUI/macOS UI from designer handoffs, Excalidraw wireframes, and local Pidge agent pipelines.
version: 1.0.0
platforms: [macos]
metadata:
  tags: [swiftui, macos, pidge, design-handoff, excalidraw, auth-dish]
  category: software-development
---

# SwiftUI Design Handoffs

Use this skill when implementing native SwiftUI/macOS code from a designer or animator handoff, especially when the input arrives through Pidge as Excalidraw JSON, design-decision markdown, animation notes, or production-polish specs for a menu bar utility such as auth-dish.

## Core workflow

1. **Triage the inbox.** List the SwiftUI queue and select the newest actionable non-complete implementation handoff:
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for swiftui --json
   ```
   Completed messages, animator reviews, and admin notices may appear in the same queue; do not blindly rework them.
2. **Claim with an explicit actor.** Current Pidge requires `--by`:
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive <msg_id> --by swiftui
   ```
3. **Read decoded payloads and referenced design files.** Payloads often name files in `/Users/max/Documents/Code/auth-dish-pipeline/`; read the design decisions and Excalidraw file, not just the inline preview.
4. **Translate intent to native macOS SwiftUI.** Treat Excalidraw as layout intent, not literal rectangle drawing. Prefer `MenuBarExtra`, semantic AppKit colors, `TextField`, `ScrollView`/`LazyVStack`, `Form`, `Button`, `contextMenu`, `confirmationDialog`, `.help`, accessibility labels, and light/dark-mode-safe materials.
5. **Preserve credential security.** Never render, log, export, or persist secret values. Copy/reveal actions should be integration seams for Keychain-backed code.
6. **Write durable outputs** to the pipeline directory:
   - `implementation-roundN.swift`
   - `implementation-notes-roundN.md`
   - `animator-handoff-roundN.json`
   - `designer-review-roundN.json`
7. **Validate before success.** For standalone SwiftUI handoff files, run:
   ```sh
   swiftc -parse-as-library -typecheck /Users/max/Documents/Code/auth-dish-pipeline/implementation-roundN.swift
   ```
   `-parse-as-library` avoids the common single-file `@main`/top-level-code diagnostic. Use parse-only only when typecheck is impractical, and label it as syntax-only.
8. **Send both outputs.** Handoff implementation/code/notes to animator; send design review back to designer.
9. **Complete the source message** only after validation and sends:
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete <msg_id> --by swiftui --summary "Round N implemented and handed off"
   ```
10. **Verify final state** with `pidge inspect <msg_id>` or safe JSON inspection. Avoid piping Pidge output directly into an interpreter; security guards can block `pidge ... | python3 ...` patterns.

## Implementation guidance

- Centralize tokens in small enums or structs: metrics, palette, motion, icons.
- Model states explicitly before writing views.
- Use small reusable views for rows, badges, logos, usage bars, toasts, footers, detail panels, overlays, and sheets.
- Respect `@Environment(\.accessibilityReduceMotion)` for drill-ins, stagger, toasts, hover/press feedback, and matched-geometry effects.
- Use `MenuBarExtra(...).menuBarExtraStyle(.window)` for simple menu-bar popovers; move to `NSStatusItem` only when reliable right-click menu behavior or deeper menu-bar control is required.
- For non-SF icon systems, keep SF Symbols as native fallback until vector/PDF assets are bundled in the app.

## Credential UI rules

- UI may show metadata: provider, env-var name, status, expiration, last used, billing/quota state, masked preview, and action availability.
- UI must not contain real key values in source artifacts, logs, JSON payloads, reviews, or notes.
- Export flows should export metadata only unless a Keychain-backed export path is explicitly approved.

## Pidge/tooling pitfalls

- `pidge list --for` can include completed or stale messages; filter by state and relevance.
- `pidge receive` needs `--by <agent>`.
- `pidge complete` needs `--by` and `--summary`; add `--payload` when it helps traceability.
- Do not finish a Pidge source message until downstream handoffs/reviews are sent and code has been typechecked.
- If the queue is empty or only contains non-actionable messages, report no work rather than inventing a round.

## References

- `references/round17-keys-page.md` — Keys page pattern: per-credential rows, monthly/prepaid vertical billing bars, Lobe Icons fallback, macOS refresh/context-menu substitutions, validation and review points.
