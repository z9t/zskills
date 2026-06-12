# Dirty Tree To Product Roadmap Pattern

Use when the user asks to move a messy active/archived project toward MVP/paid-product status while preserving work in progress.

## Core lesson

Do not treat a dirty tree as an implementation blocker to bulldoze through. First preserve and classify it. Archive by copying, not moving or deleting, then route cleanup, evaluation, architecture, security, and product work as separate lanes.

## Recommended sequence

1. Inspect available profiles before assigning work.
2. Snapshot current state with read-only commands:
   - `git status --short -- .`
   - `git diff --stat -- .`
   - targeted `git diff -- <file>` for tracked modifications
   - test command if safe/read-only
3. Create a non-destructive archive folder, e.g. `_wip_archive/YYYY-MM-DD-<purpose>/`.
4. Copy, do not move, useful untracked files and directories into the archive.
5. Save per-file patches for tracked modifications.
6. Save a deleted-tracked-file list. Do not restore or delete those files without user approval.
7. Write `MANIFEST.md` with:
   - archive timestamp and source path
   - files archived
   - tracked modifications preserved as patches
   - deleted tracked files and recoverability notes
   - likely useful / stale / unknown classification
   - no-secret scan notes
   - tests run and exact results
   - explicit statement: no deletion performed
8. Create dependent QA verification before implementation starts.
9. Add architecture/product roadmap tasks only after preservation is underway.
10. Include security review lanes early when credential custody, local APIs, customer data, or paid-product readiness are involved.

## Role routing pattern

- builder or zsoop: create the archive and manifest.
- qa-eval: independently verify archive completeness, no deletion, and tests.
- architect: update architecture/contracts and rewrite implementation plan after evidence.
- research/seek: external/provider feasibility research without live credentials.
- security team: split by surface where available:
  - sec-appsec for backend contracts and code/API boundary risks.
  - macsec for Keychain, launchd, local files, macOS permissions.
  - sec-webapp for localhost HTTP API, CORS, auth, request limits.
  - sec-forensics for archive/support-bundle/evidence trail safety.
  - soop-sec for synthesis across security reviews.
- knall: final go/no-go synthesis.

## Human gates

Ask before:

- deleting, restoring, or moving uncertain files.
- reading/copying suspected secret-bearing files.
- contacting live credential/provider services.
- mutating vaults, Keychain, provider accounts, billing, signing, publishing, or remotes.
- starting paid/customer-facing tests.

## Acceptance checks

A cleanup/roadmap kickoff is not complete until:

- archive folder exists with manifest, status, diff stat, tracked patches, untracked docs, and deleted-file list.
- no originals were deleted or restored.
- current test status is recorded.
- QA verification is queued or complete.
- implementation tasks are gated behind preservation + review.
