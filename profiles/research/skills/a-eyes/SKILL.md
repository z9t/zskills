---
name: a-eyes
description: Use when working with the current a-eyes visual feedback API in /Users/max/Documents/Code/a-eyes, including visual/video evidence, motion observations, full-page captures, workbench proof bundles, AMB packets, keyframe strips, and compare runs.
---

# a-eyes

[To be written — skill_manage could not patch the existing a-eyes skill. Updated content would include a "Self-verification discipline" section: use a-eyes on your own work before declaring victory; file existence ≠ content provenance; CLI exit codes are not UI verification.]

Current repo:

```sh
/Users/max/Documents/Code/a-eyes
```

Default service: `http://127.0.0.1:8790`.

Tailnet service: `http://local.a-eyes.dev:8790`.

The key is `logs/a-eyes-dev.key`; never print it.

## Visual fallback notes

- For local hand-drawn diagrams and Concepts.app SVG exports, see `references/local-hand-drawn-diagram-ocr.md` for extracting embedded PNGs and using macOS Vision OCR via Swift.
- Treat OCR as partial evidence. Preserve uncertain readings, and if the user supplies a transcription/handoff, treat that as authoritative over OCR guesses.

## Self-verification discipline

Use a-eyes or another visual route on your own UI/media work before declaring victory. File existence is not visual verification; CLI success and dimensions only prove the file exists and is parseable.

When local screenshots are referenced and direct visual inspection is inconclusive, fall back to the local screenshot workflow in `references/local-screenshot-inspection.md`: copy awkward filenames to simple `/tmp/shotN.png` paths, verify dimensions with PIL, and generate a low-resolution ASCII/luminance preview for broad layout triage. State the confidence level clearly if relying on this fallback.

For small SwiftUI/popover UI advice, prefer removing always-on nested scrollbars for normal-sized content. Use natural height first, then a row threshold with `Show more` / `+ N more`; reserve scrolling for genuinely long expanded content.