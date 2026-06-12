---
name: pidge-swiftui-handoff
description: Use when a SwiftUI/macOS implementer receives a local Pidge handoff from designer or animator containing Excalidraw wireframes, design decisions, implementation requirements, reviews, or production-polish specs for a native macOS/menu-bar app.
version: 1.0.0
platforms: [macos]
metadata:
  tags: [swiftui, pidge, design-handoff, macos, auth-dish]
  category: swiftui
---

# Pidge SwiftUI Handoff

Use this skill for native macOS SwiftUI implementation work driven by local Pidge agent handoffs: designer wireframes, Excalidraw JSON, design-decision markdown, animator review loops, and production refinement specs.

## Core workflow

1. Check the SwiftUI inbox:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for swiftui --json
   ```
2. Treat the list as a queue snapshot, not automatically as new work. It can contain completed, claimed, stale, and review-only messages. Prefer the newest relevant designer handoff with `state != "complete"`.
3. Claim/inspect with an explicit actor:
   ```bash
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive <msg_id> --by swiftui
   ```
4. Read decoded payloads and referenced files, usually under `/Users/max/.pidge/messages/<msg_id>/decoded/` and `/Users/max/Documents/Code/auth-dish-pipeline/`.
5. Translate wireframe intent into native macOS SwiftUI. Use `MenuBarExtra(...).menuBarExtraStyle(.window)` for simple menu-bar popovers, native controls, system colors/materials, light/dark mode, accessibility, and AppKit interop only when macOS-native and justified.
6. Write durable outputs to `/Users/max/Documents/Code/auth-dish-pipeline/`:
   - `implementation-roundN.swift`
   - `implementation-notes-roundN.md`
   - `animator-handoff-roundN.json`
   - `designer-review-roundN.json`
7. Verify standalone SwiftUI code before claiming success:
   ```bash
   xcrun swiftc -parse-as-library -typecheck /Users/max/Documents/Code/auth-dish-pipeline/implementation-roundN.swift
   ```
8. Send the animator handoff with complete code/path, notes, verification, animation hooks, reduce-motion behavior, and deviations from the design.
9. Send the designer review with implementation feedback, missing states, sizing/localization/accessibility concerns, and concrete follow-ups. For final rounds, avoid inventing churn.
10. Complete the original Pidge message only after sends and typecheck:
    ```bash
    PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge complete <msg_id> --by swiftui --summary "Round N implemented and handed off"
    ```

## SwiftUI implementation patterns

- Treat Excalidraw as layout intent, not literal drawing instructions.
- Centralize design tokens (`AuthDishMetrics`, `AuthDishPalette`, `AuthDishMotion`, `AuthDishIcon`).
- Model states explicitly before writing views.
- Keep view body code small by isolating rows, badges, logos, overlays, toasts, footers, and sheets.
- Respect Reduce Motion and high-contrast settings with environment values.
- Keep secrets Keychain-owned: UI may show metadata, placeholders, status, masked previews, and copy actions, but must not log or persist secret values.
- Prefer macOS-native controls over mobile patterns: header/toolbar refresh buttons, context menus, help tooltips, forms/lists, and keyboard shortcuts.
- For production-polish wireframes, keep resolver/service APIs separate from UI so real backend/cache/network code can replace demo scaffolding.

## Pidge/tooling pitfalls

- `pidge list --for` can return completed messages; filter by state and relevance before acting.
- `pidge receive` requires `--by <agent>` on newer Pidge versions.
- `pidge complete` requires `--by` and `--summary`; include `--payload` when useful for traceability.
- Avoid piping Pidge output directly into an interpreter (`pidge ... | python3 ...`); security guards may block pipe-to-interpreter patterns. Inspect JSON with normal tool flows, save JSON first, or capture JSON as data inside a controlled helper.
- Do not complete incoming messages until animator/designer messages have been sent and the implementation has been typechecked.
- Single-file handoffs with `@main` should typecheck with `xcrun swiftc -parse-as-library -typecheck`; plain `swiftc -typecheck` can emit a misleading top-level-code diagnostic.

## References

- `references/round18-keys-page-refinements.md` — Keys page refinements: matchedGeometry provider logos, monthly/prepaid vertical billing bars, provider asset fallbacks, security seams, and SwiftUI verification notes.
