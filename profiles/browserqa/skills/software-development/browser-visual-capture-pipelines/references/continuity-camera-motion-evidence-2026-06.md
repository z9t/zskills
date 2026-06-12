# Continuity Camera Motion Evidence Pattern (2026-06)

Use when a visual QA task needs proof from a physical device or control surface, not just DOM/browser state. Example source session: Deck-Bench / SwarmDeck all-mode verification with iPhone Continuity Camera observing an APC-style pad/controller.

## Pattern

1. Verify software state first.
   - Start/restart the local server if needed.
   - Run API/DOM/browser smoke tests.
   - Exercise every mode endpoint or UI path required by the contract.
   - Restore runtime state after destructive or mode-switching dry-runs.
2. Then collect physical evidence with Continuity Camera.
   - Enumerate AVFoundation devices and prefer an explicit iPhone / Desk View camera when the user asks for Continuity Camera.
   - Record a short video while performing the physical action.
   - Generate both a raw sampled frame sheet and a selected/motion keyframe sheet.
   - Emit a machine-readable packet/manifest with video path, selected frame count, raw frame count, thresholds, and accept/reject reason.
3. Treat the camera heuristic as evidence gating, not decoration.
   - If selected_count is below minimum, reject the physical-evidence run even when the UI looks plausible.
   - Investigate the crop/ROI and threshold before claiming success.
4. Accept only after both layers pass:
   - software smoke/all-mode checks pass, and
   - continuity-camera motion packet meets the minimum evidence threshold.

## ROI / Crop Pitfall

A fixed crop can silently watch the wrong region of the desk. In the Deck-Bench session, the initial crop mostly scored the lower fader/branding band while the pad matrix movement was visible higher in the frame. The correct fix was not to lower the threshold or waive the evidence. The fix was to adjust the ROI so it included the physical pad matrix for the current desk angle while avoiding bright screen regions above it.

Heuristic debugging checklist:

- Inspect the sampled frame sheet and selected keyframe sheet.
- Ask whether selected frames show the actual physical control/action, not just reflections or screen flashes.
- Prefer crop changes that include the physical control surface and exclude high-variance unrelated areas.
- Keep a strict minimum selected-frame count so the packet can reject weak evidence.
- Record the crop/threshold values in the manifest so later agents can reproduce the evidence path.

## Report Shape

For final reports, include:

- exact server URL and commands/run names where useful,
- software smoke result summary,
- full mode list or count exercised,
- camera device names used,
- selected_count, raw_count, minimum selected frames, and accept/reject reason,
- paths to manifest, video, selected keyframes, raw frame sheet, and JSON packet,
- any restart/retry that changed the outcome, framed as a verified rerun rather than a pass-by-retry.

The useful lesson is the two-layer proof: browser state can pass while physical evidence fails, and the camera evidence is only real if the ROI watches the thing that moved. There is no spoon.
