# auth-dish Pidge Animator Workflow (extracted from Round 13 session)

## Trigger
- Profile = animator
- Inbox contains handoff from swiftui with payload.json containing SwiftUI code for MenuBarExtra popover (CredentialList, Detail, BillingStack, ProviderLogoView, ToastView, InlineErrorBanner, ResetConfirmationSheet, Footer with matchedGeometry, etc.)

## Exact sequence used in successful round
1. `pidge list --for animator --json` → identify newest `new` msg_id from swiftui (e.g. msg_20260525_013112_9cd1e213)
2. `pidge receive <msg_id> --by animator` → populates ~/.pidge/messages/<id>/decoded/ and artifacts/
3. `read_file` on:
   - decoded/payload.json (animation_targets list, summary, implementation_notes)
   - artifacts/implementation-round13.swift (full code)
   - artifacts/implementation-notes-round13.md (what was translated, animation hooks)
4. Review:
   - Isolated views = high animation surface (BillingStack perfect for stagger, ProviderLogoView for appear/morph, banners/toasts/sheets for transitions).
   - Existing Motion enum, reduceMotion guards, button styles already present — good foundation.
5. Polish by extending:
   - Add stagger states + .animation(delay) in BillingStack onAppear.
   - Enhance ProviderLogoView with @State loadedImage, .transition(.scale.opacity), matchedGeometry for fallback.
   - InlineErrorBanner: .offset + shake Animation on message change + asymmetric bannerTransition.
   - ToastView: local isVisible + scale/offset/spring.
   - Reset sheet: .transition on sheet, buttonScale state synced to enabled.
   - Update AuthDishMotion with new constants (logoAppear, badgeStagger, errorShake, refined toast).
   - Ensure all .animation() respect reduceMotion.
6. Write combined polished file to pipeline/implementation-round13-animator.swift (include comments on what was added).
7. Create handoff JSON with summary, notes, path.
8. `pidge send ... --to designer --kind handoff ...`
9. `pidge send ... --to swiftui --kind review ...` (highlight friendly structure + suggestions like ForEach id + matchedGeometry drill-in).
10. `pidge complete <msg_id> --by animator --summary "..."`

## Lessons / Pitfalls addressed in this update
- Terminal `pidge receive` output truncates large payload — always read_file the decoded/artifact files.
- computer_use useful for native app review (e.g. open compiled app in Preview or Simulator) but never for editing the Swift code itself.
- SwiftUI best practice reinforced: isolated components + explicit Animation enum + reduceMotion = animator heaven. Future rounds should push for more .id() on lists and namespace for shared element transitions.

This reference makes future animator rounds faster and more consistent. Update this file with new rounds as patterns evolve.