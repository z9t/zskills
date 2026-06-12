# auth-dish Menu Bar App Animation Guidelines (animator profile)

## Core Principles
- **Subtle & Native**: Use `.spring(response: 0.38, dampingFraction: 0.88)`, `.interactiveSpring`, quick easeOut (0.16s). No flashy web animations.
- **Purposeful Motion**: Communicate state (loading, selection, error, success), delight on press/transition, guide attention (badges, quota updates).
- **prefersReducedMotion**: All animations must respect `@Environment(\.accessibilityReduceMotion)`. Fall back to `.identity`, disable shimmers/pulses/staggers, instant state changes.
- **Matched Geometry**: Use for footer icon → usage header transition.
- **Centralized Tokens**: Keep all timings in `AuthDishMotion` enum (surfaceSpring, quick, progress, statePulse, stagger, surfaceTransition).

## Key Animation Surfaces (add these opportunistically)
- **Popover Entry**: `.transition(.opacity.combined(with: .scale(scale: 0.95)))` + spring on root view.
- **Button Press**: `AuthDishSquishButtonStyle` with `.scaleEffect(0.94)` + interactiveSpring + optional subtle NSHapticFeedbackManager.
- **List Rows / Filtering**: Asymmetric `.move(edge: .leading).combined(with: .opacity)` insertion, scale removal, keyed by ID.
- **Badge (expiringSoonCount)**: `.scaleEffect(badge > 0 ? 1 : 0.6).transition(.scale(scale: 0.72).combined(with: .opacity))` with `AuthDishMotion.quick`, keyed on `badge`.
- **Quota Card States**: `.shimmer(isActive:)` (lightweight native overlay, clipped, no hit testing), pulse on stale (opacity 0.82↔1.0), status tint/background color transition with quick animation.
- **Timeline / Expirations**: Conditional insertion with `.move(edge: .top).combined(with: .opacity)`, staggered via `visibleIDs` set or stagger(index:), keyed on `visibleExpirationIDs`.
- **Loading / Refresh**: Rotating icon with linear repeat, shimmer on cards, progress bar width with `.easeOut(duration: 0.34)`.
- **Toast**: `.move(edge: .bottom).combined(with: .opacity)`, auto-dismiss.
- **Screen Transitions**: Asymmetric surface transition (trailing-in/leading-out + scale + opacity) with spring, keyed on `activeScreen`.
- **Empty / Error States**: Scale + opacity, shake on error if appropriate (but keep subtle).

## Implementation Patterns from Round 10/11
- `ShimmerModifier` as private ViewModifier with phase animation (1.1s linear repeat).
- `didAppear` + stagger for quota cards.
- `visibleExpirationIDs` set with delayed `withAnimation` for reveal.
- Explicit `reduceMotion ? nil : Animation` in most places.
- `matchedGeometryEffect` on usage footer icon.
- `AuthDishSquishButtonStyle` for all footer buttons.

## Output Requirements
- Update `implementation-roundN.swift` in-place with new animations.
- Produce detailed animation notes: what added, why, UX impact, reduceMotion handling.
- Send handoff JSON to designer + review JSON to swiftui via pidge.
- Update `design-decisions-roundN.md` with latest specs.

These guidelines ensure consistent, delightful, accessible motion across rounds. Consult this file when reviewing SwiftUI payloads for the auth-dish project.