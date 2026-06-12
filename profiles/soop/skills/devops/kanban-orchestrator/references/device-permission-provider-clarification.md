# Device permission / provider clarification during active Kanban plans

Use this when the user reports a macOS/iOS permission prompt, a missed camera/microphone prompt, or clarifies which physical device/provider they actually wanted while an active Kanban graph is running.

## Pattern

1. Do not guess from memory. Inspect the relevant active cards with `hermes kanban show <task_id> --json`, especially cards in `blocked` with `review-required` handoffs.
2. Read worker comments/handoffs before telling the user what happened. The prompt may already have been consumed, declined, timed out, or avoided by a read-only probe.
3. Separate three things explicitly:
   - what device/provider was actually used in verified evidence;
   - what device/provider the user prefers;
   - which fallback/remote path remains planned.
4. If the user clarifies preference, comment the affected implementation, QA, and synthesis cards immediately. Do not rely only on chat context.
5. If the clarification changes acceptance semantics, create a small gating card rather than editing implementation yourself. Link it into the QA gate so review cannot pass under the old assumption.
6. If an old provider is demoted to fallback, keep its card alive unless the user asks to archive it; unlink it from the critical-path QA only when it truly should no longer block the MVP.
7. When reporting back, say whether a new permission prompt is actually expected. Some follow-up checks (device listing, `system_profiler`, AVFoundation enumeration) may not trigger Camera/Microphone permission prompts.

## Example shape

A user wanted iPad hardware, but a Continuity Camera worker had tested only an iPhone camera. Correct orchestration was:

- inspect the Continuity provider card and its review-required handoff;
- inspect the iPad-first/provider-selection card;
- add/comment the user's clarification: iPad preferred, iPhone acceptable fallback;
- create or verify a gating card that checks whether iPad appears in AVFoundation;
- link that card into Continuity QA and full integration QA;
- preserve Pushcut/Shortcut as the actual iPad hardware fallback path if iPad is not locally exposed.

## User-facing wording

Prefer concise, grounded status:

```text
No new prompt is expected right now. The worker already captured with <device>, and the iPad-first check used device-listing commands that do not necessarily trigger Camera permission. Current state: <preferred device> is/is not locally visible; <fallback> remains available; <remote provider> remains planned for actual hardware if needed.
```
