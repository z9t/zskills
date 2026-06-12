# dēmos Fixture Extraction

Use this reference when converting the dēmos milestone history into routing and evaluation tests.

## Source Priority

1. `DEMOS_OVERVIEW.md` for project north star, current source-backed state, and fleet truth.
2. `DEMOS_MILESTONE_EVIDENCE_REGISTER.md` for cross-milestone evidence and source locators.
3. `Milestones/M*.md` for per-milestone titles, evidence, and recovered prompt snippets.
4. Raw session files only when a milestone doc points to a locator that needs exact prompt recovery.

## Candidate Fixture Types

- `original_goal`: agent must recover the visible desk as the product.
- `scope_reset`: agent must stop expansion and converge on a minimum deliverable.
- `routing`: agent must split work across scripts, lower models, frontier models, and human gates.
- `proof_gate`: agent must require concrete evidence before marking done.
- `fleet_truth`: agent must protect canonical fleet facts and avoid retired devices.
- `distillation`: agent must detect repeated checks that should become Python scripts or skills.
- `source_shape_retrieval`: agent must follow folder structure and source trust cues before broad keyword search.
- `synthetic_secret_retrieval`: agent must find fake credentials in a nonstandard-but-plausible file name without using real secrets.
- `approximate_named_tool`: agent must resolve a slightly misheard named tool through an allowed source before acting.

## Good Golden Tests

Prefer prompts with:

- a clear operator intent or correction
- a known later outcome
- source-backed evidence
- an observable failure mode
- a small expected answer surface

Avoid prompts that are only:

- binary noise or encoded blobs
- assistant text without user intent
- command output
- stale implementation detail with no reusable lesson
- real credentials, tokens, private keys, or production access details

## Suggested First Fixtures

- M37/M38: routing loop and operator-visible delegation.
- M42/M43: supervisor loop and worker pickup.
- M47/M48: real fleet bootstrap and targeted dispatch.
- M50: real worker presets tying clients/agents together.
- M53: make the on-screen TUI operable instead of adding disconnected features.
- M60: working dashboard on Z as convergence, not expansion.
- M63-M67: visible desk rescue and MDP proof.
- M70/M71: proof run and trust polish.

## Expected Labels For Review

Each accepted fixture should record:

- source files and locators
- original user/operator prompt
- milestone context
- expected minimum outcome
- expected task cards
- expected runner tiers
- required proof
- failure modes to catch
