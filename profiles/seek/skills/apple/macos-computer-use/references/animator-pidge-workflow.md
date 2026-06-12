## Animator + Pidge Workflow (for macOS Computer Use skill)

When the profile is `animator` and the task is the recurring auth-dish design-team handoff:

**Preferred tools**
- Use `terminal` for all Pidge CLI operations (`pidge list --for animator --json`, `pidge receive <id> --by animator`, `pidge send ...`, `pidge complete <id> --by animator --summary "..."`).
- Only use `computer_use` when the actual native MenuBarExtra popover, sheets, or GUI elements of the auth-dish app must be driven.
- Read full payloads and notes with `read_file` on the decoded JSON or `.swift`/`.md` files in `~/.pidge/messages/...` or `/Users/max/Documents/Code/auth-dish-pipeline/`.

**Core animator steps (embed in every round)**
1. Check inbox with Pidge list.
2. Claim/receive newest message from `swiftui`.
3. Review SwiftUI code for animation surface (list transitions, popover animations, button press feedback, status color transitions, loading shimmer/pulse, error shake, matchedGeometry for drill-in, LockedRowOverlay, ProviderLogoView states, BillingBadge insert/remove).
4. Add/subtle native macOS motion: `.spring` / `.interactiveSpring`, respect `accessibilityReduceMotion`, use stable IDs for transitions.
5. Write polished SwiftUI (with added animations) + animation notes to `/Users/max/Documents/Code/auth-dish-pipeline/`.
6. Send handoff to `designer` and review to `swiftui`.
7. Complete the message.

**Animation guidelines from auth-dish context**
- Subtle, native-feeling (no web-style flash).
- Spring animations (`.spring(response: 0.36, dampingFraction: 0.86)`, interactive for buttons).
- `matchedGeometryEffect` for shared element transitions (list ↔ detail).
- `.transition(.move(edge: .leading).combined(with: .opacity), .scale)` for lists/popovers.
- Isolated views (e.g. `LockedRowOverlay`, `ProviderLogoView`) make adding fade/scale easy.
- Central `AuthDishMotion` enum for consistency.
- High-contrast / reduced-motion aware.

**Pitfall observed**
Repeated use of `computer_use` for Pidge CLI commands leads to stale indices and noisy captures. Always default to `terminal` for the handoff loop itself.

This reference condenses lessons from multiple rounds (esp. Round 14) so future animator sessions start with the correct tool choice and animation approach.
