---
name: browser-visual-capture-pipelines
description: "Build and optimize browser-based visual capture services: full-page screenshots, viewport artifacts, motion flags, and workbench-friendly manifests."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [browser, playwright, screenshots, visual-qa, full-page-capture, manifests]
---

# Browser Visual Capture Pipelines

Use this skill when adding, debugging, or optimizing browser screenshot capture for visual QA systems, agent workbenches, website builders, crawlers, or design-intelligence tools.

## Triggers

- User asks for fast full-page screenshots, not fullscreen/desktop screenshots.
- Need to integrate screenshots with tools like visual QA, web crawlers, design brief generators, or workbench manifests.
- Need high resolution and low file size simultaneously.
- Need to flag likely animation for a later motion pass without doing full motion capture.
- Existing capture service is too slow because it launches a browser per request or writes unnecessary artifacts.

## Capture Semantics

1. Clarify or infer "full-page" vs "fullscreen" immediately.
   - Full-page means webpage scrollable document capture via browser automation.
   - Fullscreen means operating-system display capture; do not use that unless explicitly requested.
2. Keep the endpoint contract local-file-first when artifacts are consumed by agents/workbenches:
   - artifact route/URL for preview,
   - absolute local path in manifest/provenance,
   - media type,
   - size/state/staleness where possible.
3. Preserve backwards-compatible aliases where practical:
   - `artifacts.fullPage` for existing callers,
   - `artifacts.screenshot` for generic screenshot consumers.

## Fast Path Design

1. Reuse a shared browser instance.
   - Launching Chromium for every request dominates latency.
   - Keep a process-level `sharedBrowserPromise`; create/close pages per capture.
   - Reset the shared promise if browser launch fails or the browser disconnects.
   - Close the shared browser on SIGINT/SIGTERM.
2. Start timing before page creation if latency claims include the user-visible request path.
3. Use one artifact by default.
   - Avoid writing both viewport and full-page screenshots unless a downstream consumer requires both.
   - Make viewport capture opt-in via `includeViewport` or equivalent.
4. Default to JPEG for photographic/general website capture.
   - JPEG quality around 78-82 is a good default for low file size with usable review quality.
   - Offer PNG for lossless/debug uses.
5. Support device scale factor separately from CSS viewport.
   - `deviceScaleFactor: 2` gives hi-res review while keeping the same layout breakpoint.
   - Clamp DPR to a sane range, usually 1-3.
6. Keep settle delay low and configurable.
   - Default around 100ms for speed.
   - Allow `settleMs: 0` for static/local pages.
7. Use Playwright screenshot options deliberately:
   - `fullPage: true` for full-page.
   - `type: 'jpeg'|'png'`.
   - `quality` only for JPEG.
   - `scale: 'device'` for hi-res pixels, or `scale: 'css'` for smaller CSS-pixel captures.
   - `caret: 'hide'` to avoid blinking cursor noise.
   - `animations: 'disabled'` only when caller asks; disabling can change visuals.

## Cheap Animation Flag

For a later motion/AMB pass, add a quick in-page heuristic after navigation:

- `document.getAnimations()` with `playState === 'running'`.
- playing `<video>` elements: not paused, not ended, readyState > 2.
- animated GIF image URLs (`.gif` in currentSrc/src).
- `<marquee>` as a legacy signal.

Return a compact object:

```json
{
  "likelyAnimated": true,
  "cssAnimations": 5,
  "videoPlaying": 0,
  "animatedImages": 0,
  "marquee": 0
}
```

This is a triage flag, not proof of motion. Use a real multi-frame diff/motion packet when the user needs motion evidence.

## Output Contract Checklist

A good full-page response includes:

- `ok`, `tool`, `mode`, `runId`, `url`.
- `viewport` and `deviceScaleFactor`.
- `page.title`, `page.finalUrl`, `page.scrollWidth`, `page.scrollHeight`, DPR.
- `screenshot.format`, `quality`, `scale`, `mediaType`.
- `animation.likelyAnimated` and counts.
- `elapsedMs`.
- `artifacts.runDir`, `artifacts.fullPage`, `artifacts.screenshot`, `artifacts.fullPageJson`, `artifacts.manifest`.
- `artifacts.viewport` only when generated.
- `provenance.manifest` local path and route.

## Workbench / Multi-tool Integration

When another tool needs a workbench manifest:

1. Let the generic full-page endpoint remain fast by default.
2. Have the workbench adapter request `includeViewport: true` only for panes that require viewport artifacts.
3. Materialize files with extensions and media types derived from the screenshot result, not hard-coded `.png`.
4. Keep motion artifacts separate: viewport/full-page capture should only flag likely animation; motion capture can run later.

## Physical / Continuity Camera Evidence

Use this when visual QA crosses from browser pixels into physical controls, mobile camera feeds, desks, devices, or hardware workbenches.

1. Prove software state and physical state separately.
   - Browser/API/DOM smoke proves the app contract.
   - Continuity Camera/video motion evidence proves the physical surface moved or displayed the expected change.
2. Prefer an explicit camera device selection when the user asks for Continuity Camera; record device names in the report.
3. Generate both human-reviewable artifacts and a machine-readable packet:
   - recorded video,
   - raw sampled frame sheet,
   - selected/motion keyframe sheet,
   - JSON manifest/packet with counts, thresholds, crop/ROI, and accept/reject reason.
4. Treat motion selection as a gate. If the keyframe count misses the minimum, reject the evidence run and debug the ROI/threshold instead of declaring success from appearances.
5. When a run fails then passes after a restart or crop fix, say so plainly and cite the verified rerun. The retry pattern is valid; the failed run is not the result.

See `references/continuity-camera-motion-evidence-2026-06.md` for a concrete Deck-Bench / SwarmDeck evidence pattern and ROI pitfall.

## Pitfalls

- Do not confuse full-page capture with fullscreen capture.
- Do not hard-code PNG paths after adding JPEG support; update routes, local filenames, media types, manifests, and upstream paths together.
- Do not write a viewport artifact by default if speed is the primary goal.
- Do not claim "hi-res" from a larger viewport alone; use DPR to increase capture resolution while preserving responsive breakpoint.
- Do not make the animation flag block capture. It should be cheap and best-effort.
- Do not remove existing artifact keys without adding aliases; downstream agents often key on old names.

## Verification

Run at minimum:

1. Syntax checks for changed scripts.
2. A static full-page capture with JPEG and DPR 2; verify output path, file type, pixel dimensions, and file size.
3. An animated fixture/page; verify `animation.likelyAnimated` is true.
4. Any workbench/manifest capture path; verify artifacts materialize with correct extensions and media types.
5. Existing smoke tests to catch compatibility regressions.
6. For physical-control or Continuity Camera tasks, verify the motion packet independently: selected frames meet the minimum, the ROI covers the actual moving surface, and the report includes the video/keyframe/manifest paths.

## Reference

- `references/a-eyes-fast-full-page-capture-2026-05.md` records a concrete a-eyes implementation pattern and verification transcript.
- `references/continuity-camera-motion-evidence-2026-06.md` records a Continuity Camera physical-motion evidence pattern, including ROI/crop debugging for hardware/workbench verification.