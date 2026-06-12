---
name: swiftui-pidge-animator-role
description: Polish SwiftUI implementations with native macOS animations in the auth-dish Pidge design handoff loop (animator role). Review code for motion opportunities, add subtle springs/press feedback/drill-ins/toasts, write polished file + notes, send handoffs to designer and swiftui, complete message.
version: 1.2.0
platforms: [macos]
category: creative
---

# SwiftUI Pidge Animator Role

Use this skill when the active Hermes profile is `animator` and a Pidge handoff from `swiftui` arrives containing SwiftUI code for the auth-dish menu bar credential app. The goal is to enhance the implementation with purposeful, native-feeling motion while respecting macOS conventions and `prefersReducedMotion`.

## Trigger
- Pidge message with `to: \"animator\"`, kind containing \"handoff\" or \"swiftui_implementation\", and payload with SwiftUI code, `KeysMotion` / animation hooks, or implementation notes mentioning transitions, list, detail, toast, billing bars, status pills, empty/loading states, refresh button, logo fallbacks.

## Canonical Steps

1. **Inbox check**
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge list --for animator --json
   ```
   Identify newest `state: \"new\"` (or \"claimed\") message.

2. **Claim**
   ```sh
   PIDGE_ROOT=/Users/max/.pidge /Users/max/Documents/Code/pidge/pidge receive <msg_id> --by animator
   ```
   **Pitfall**: The CLI requires the `--by animator` flag (or equivalent role). Omitting it produces \"required arguments\" error. Always include `--by <role>`.

   **New pattern from Round 18**: After `receive`, read both the decoded `payload.json` *and* the referenced implementation file in `/Users/max/Documents/Code/auth-dish-pipeline/`. The payload now reliably includes `animation_hooks`, `needs_animation`, `implemented`, `changes`, and `verification` sections — use these to prioritize work (e.g. tune refresh spin to avoid snap on completion, add matchedGeometryEffect for ProviderLogoView between list and detail where suggested, polish EmptyKeysView with explicit appear-scale state from 0.85).

3. **Inspect payload & files**
   - Read decoded payload.json and implementation-roundN.swift (or -polished variant or -integrated.swift) from the message directory or the referenced code_path in `/Users/max/Documents/Code/auth-dish-pipeline/`.
   - Note existing `KeysMotion` enum, transitions, stable `id`s, reduced-motion guards, and the new `animation_hooks` / `needs_animation` arrays.

4. **Polish with native motion** (subtle, purposeful, no unnecessary movement)
   - **Press feedback**: Add `.scaleEffect(isPressed ? 0.98 : 1.0)` + `DragGesture(minimumDistance: 0)` driving fast spring (`rowTap`).
   - **Refresh spin**: On `isRefreshing` change, start linear repeatForever; on false, short easeOut reset to 0° to eliminate snap. Guard with reduceMotion.
   - **List / mutations**: Use `withAnimation(KeysMotion.list)`; `.animation(..., value: filteredKeys)` + per-row delay on LazyVStack with `.id(key.id)`.
   - **Drill-in / detail**: Directional `.move(edge: .trailing).combined(with: .opacity)`. Add `@Namespace` at popover root (or ZStack) and pass down for `matchedGeometryEffect(id: \"provider-logo-\\(key.id)\", in: namespace, properties: .frame, anchor: .center)` on shared ProviderLogoView instances (both Image and monogram fallback).
   - **Empty state**: Explicit `@State appeared = false` + scale from 0.85 with spring + delay for icon. Combine with transition. Set in `.onAppear`.
   - **Status / billing / toasts**: `.animation(KeysMotion.statusChange)` or dedicated springs for color/fill changes. Toast uses bottom move + opacity.
   - Always wrap custom animations with `@Environment(\\.accessibilityReduceMotion)` and fallback to `.opacity` or `.default`.
   - Prefer `.spring` / `.interactiveSpring`; update `KeysMotion` enum with refined values (see references). Round 18 example: `logoMatch = Animation.spring(response: 0.28, dampingFraction: 0.85)`.

5. **Output artifacts** to `/Users/max/Documents/Code/auth-dish-pipeline/`:
   - `implementation-roundN-polished.swift` (full updated code with enhancements).
   - `animation-notes-roundN.md` explaining additions, springs used, UX impact, and review points.

6. **Handoffs**
   - To **designer**: `pidge send --from animator --to designer --kind handoff --summary \"Round N polished: [list key animations]\" --payload /path/to/animator-handoff-roundN.json`
   - To **swiftui**: `pidge send --from animator --to swiftui --kind review --summary \"Review of Round N: ...\" --payload /path/to/review-to-swiftui-roundN.json`
   - Then `pidge complete <msg_id> --by animator --summary \"Applied Round N logo matchedGeometry spring tuning from animator feedback\" --payload ...` (adapt summary to actual changes).

7. **Complete the message** with accurate summary referencing added motion.

## Key Principles (auth-dish specific)
- Motion-first but restrained: every animation must communicate, delight, or guide attention. No web-style flash.
- Springs preferred (`.spring` or `.interactiveSpring`).
- `matchedGeometryEffect` for shared element transitions (especially logos) when namespace available. Use stable credential.id-derived ID.
- `.transition(.move, .opacity, .scale)` for lists, panels, empty states, toasts.
- Empty and loading states matter — gentle scale/rotation > heavy shimmer in menu-bar context.
- Always respect `prefersReducedMotion`.
- Use payload `needs_animation`, `animation_hooks`, `changes`, and `notes` to focus efforts and provide targeted feedback in reviews. When swiftui sends an integrated confirmation (inline-json with `changes` array), treat as closed loop: review, update references if new, complete without new polish.

## Pitfalls
- Pidge `receive` without `--by <role>` fails.
- Over-polishing with heavy animations feels non-native in a menu-bar app.
- Forgetting to expose `Namespace.ID` at the popover root/ZStack (or top-level AuthDishPopover) makes list-to-detail `matchedGeometryEffect` harder in future rounds. Always declare `@Namespace private var logoNamespace` at the highest practical level and pass it down.
- Not gating animations behind `@Environment(\\.accessibilityReduceMotion)` value.
- Refresh spin snapping on completion when `isRefreshing` toggles false (fixed in Round 18 by resetting `rotation = 0` with short easeOut animation inside `.onChange` guard).
- Missing explicit `@State private var appeared = false` + `.onAppear` for scale-in effects on EmptyKeysView (icon from 0.85 → 1.0 with delay). Simple `.transition(.scale)` alone is insufficient for purposeful empty-state delight.
- When swiftui already integrated animator feedback (as in the Round 18 follow-up payload with inline-json changes to KeysMotion.logoMatch response 0.28/damping 0.85), treat the message as confirmation. Review the tuned values, namespace usage, and ReducedMotion notes; then `pidge complete` immediately. Do not re-polish or create duplicate polished.swift. Update this skill's references immediately with the new pattern.

## References
- `references/round18-animator-learnings.md` — concrete techniques from Round 18 (refresh reset to avoid snap, matchedGeometry ID derivation from credential.id, EmptyKeysView explicit appear state for scale, payload `animation_hooks` / integrated feedback handling, tuned KeysMotion.logoMatch = spring(response: 0.28, dampingFraction: 0.85), review template for confirmation messages).
- `references/round17-animator-polish-patterns.md` — prior patterns (if present).

This skill consolidates the animator half of the auth-dish Pidge loop. Update it after every round with new techniques, refined springs, or payload changes. The class-level approach avoids one-off per-round skills.