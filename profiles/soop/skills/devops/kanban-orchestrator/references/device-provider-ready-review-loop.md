# Device provider ready / review-required loop

Use this when a user says a physical device is now ready/in position, asks "how is it travelling?", or reports a permission/camera signal during an active Kanban run.

## Pattern

1. Inspect the relevant implementation, QA, and synthesis cards with `hermes kanban show <id> --json`.
2. If implementation cards are `blocked` with `review-required`, do not merely summarize them. Verify the worker's explicit claims with the cheapest safe checks:
   - advertised test command (`npm run check`, `node --test ...`, etc.)
   - existence/type of produced artifacts (`file`, manifest JSON shape, checksum/path fields)
   - acceptance-critical metadata (producer, artifact_kind, capture_mode, provider_strategy)
3. If the user reports the device is now ready, comment that fact onto the relevant implementation/QA cards before dispatching. This gives the worker live context without losing the audit trail.
4. Complete review-required gates only after verification, with metadata that separates:
   - what was truly proven by command output
   - what was only a synthetic/mock smoke
   - what remains a hardware/manual path
5. Immediately run a dispatcher pass so dependent QA/synthesis cards can start.
6. If a downstream synthesis/review profile is crash-looping because of profile setup/auth, do not let it burn retries forever. Reassign the card with `--reclaim` to a working existing profile and dispatch again.

## Device-provider caveat

Never let a working fallback device satisfy a different requested device silently. Example: an iPhone Continuity Camera capture can prove the local physical-camera MVP, but it must not be reported as proving iPad hardware. Record provider semantics explicitly:

- preferred device requested by the user
- local fallback device actually tested
- remote/fallback provider for the unavailable hardware
- whether the acceptance gate is complete for the MVP or only for one provider lane

## Good completion metadata

Include fields like:

```json
{
  "reviewed_by": "soop",
  "verification_commands": ["npm run check", "node --test ...", "file .../captures/phone.jpg"],
  "verified_artifact": "/absolute/path/to/captures/phone.jpg",
  "verified_manifest": "/absolute/path/to/manifest.json",
  "artifact_kind": "phone-screenshot",
  "producer": "continuity-camera-avfoundation",
  "caveat": "Completes local phone Continuity MVP, not iPad hardware path."
}
```
