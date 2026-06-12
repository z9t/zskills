# Session 2026-05-25: SOUL Tools Not Installed

## What Happened

Three profiles (animator, designer, swiftui) had SOUL.md files listing 6-9 tools/skills each. None of those skills were actually installed in the profile's `skills/` directory.

- **Animator SOUL listed:** manim-video, p5js, touchdesigner-mcp, comfyui, ascii-video, motion-shutter, hyperframes, baoyu-comic, songwriting-and-ai-music
- **Designer SOUL listed:** claude-design, architecture-diagram, excalidraw, p5js, pixel-art, sketch, popular-web-designs
- **SwiftUI SOUL listed:** macos-menu-bar-app, emoji-menubar-icon, menu-bar-mirror, swiftui-pro, macos-status-item-utility, macos-automation-handoff

**Reality:** Only the three Codex-created skills made it into swiftui's skills folder. The rest were listed in SOUL but absent on disk. Animator had zero custom skills installed despite a 2400-char SOUL describing them.

## Root Cause

Wrote SOUL.md files based on what tools the profile SHOULD have, not what was actually installed. Never ran `hermes -p <profile> skills list` to verify before calling it done.

## Correct Pattern

1. Install skills FIRST (`skill_manage` or `write_file` into `skills/`)
2. Write SOUL SECOND, referencing only installed skills
3. Verify with `hermes -p <profile> skills list` before the user discovers the gap

## User Feedback

"it's too late now, they're in the middle of something. I went to go to use it, and it's not there."

The user discovered skills were missing when they tried to use the profiles — not from a pre-deployment check.

## Preventative

After writing any SOUL.md, run: `ls ~/.hermes/profiles/<profile>/skills/` and confirm every tool mentioned in SOUL exists as a skill directory.
