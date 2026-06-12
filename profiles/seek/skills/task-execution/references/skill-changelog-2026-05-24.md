# Task Execution — Skill Updates (24-25 May 2026)

## Skills Updated

- **`avoiding-bot-detection/SKILL.md`**: Already comprehensive — contained Mullvad rotation, UA rotation, and Tailscale coexistence from earlier in session.

- **`avoiding-bot-detection/references/openrouter-nvidia-embedding-fix.md`**: NEW reference — NVIDIA embedding model doesn't support base64 encoding. OpenAI client defaults to base64, causing "No embedding data received" errors. Fix: patch to "float" encoding.

- **`scraping-javascript-sites/SKILL.md`**: Added UA rotation section with 7-user-agent pool and Playwright code. Added Mullvad IP rotation section with relay list, rotation function, and integration with scraper loop.

- **`deletion-safety/SKILL.md`**: Added "Certainty Awareness" section — non-deletion assumptions that lead to deletion-like impulsiveness need the same gate logic. Verify before acting, count before dismissing.

- **`task-execution/SKILL.md`**: Already had the active-edits rule and certainty rules added earlier in session. Reference file `active-edits-awareness.md` now present.

## Reference Files Added

| Skill | Reference | Purpose |
|-------|-----------|---------|
| task-execution | `references/active-edits-awareness.md` | Don't overwrite someone else's active edits |
| avoiding-bot-detection | `references/openrouter-nvidia-embedding-fix.md` | OpenRouter + NVIDIA embedding encoding format fix |

## Overlap Notes

- `scraping-javascript-sites` and `avoiding-bot-detection` both reference UA rotation and Mullvad rotation. This is intentional — one is the scraping workflow, the other is the anti-detection cross-cutting concern. They reference each other in their SKILL.md bodies.
