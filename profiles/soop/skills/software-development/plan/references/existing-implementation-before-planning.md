# Existing implementation before planning

Use this reference when planning work that integrates, revives, or replaces an existing project/module.

## Trigger

The user says or implies that an existing project is already far along, archived, partially implemented, or should donate functionality to the target project.

Examples:
- “Have you checked X? It was pretty far along.”
- “Use X’s functionality inside Y.”
- “Revive this archived project.”
- “Absorb/merge this project into another one.”

## Required planning posture

Before writing or finalising an implementation plan:

1. Inspect the existing project’s current state.
   - List source and test files.
   - Read README/runbooks/design docs.
   - Read the modules that seem to implement the requested capability.
   - Check recent git history if available.
2. Run safe, read-only validation if feasible.
   - Prefer targeted tests for the relevant modules.
   - Run the full suite only if it is local/offline and low-risk.
   - Record exact commands and outputs in the plan or addendum.
3. Classify the project’s maturity.
   - Concept only.
   - Scaffold.
   - Partially implemented.
   - Working/tested subsystem.
   - Product-ready except for integration/custody/distribution.
4. Decide whether to build, port, adapt, wrap, or replace.
   - Do not plan a from-scratch rebuild if a working tested subsystem exists.
   - Prefer preserving green tests and porting behavior under the new boundary.
   - Identify which parts are reusable and which must be replaced for safety/product reasons.
5. Preserve caveats.
   - Dirty working tree.
   - Runtime databases or secrets to avoid copying.
   - Legacy credential paths that conflict with the target architecture.
   - Tests that pass only under specific safe conditions.

## AuthDish/Poolette session lesson

A first plan treated Poolette mostly as conceptual source material. After deeper inspection, Poolette had a green test suite, OpenAI-compatible HTTP API, request classification, provider/model routing, scoped keys/grants, spend/usage ledger, provider health/failover, prompt-memory gates, and admin exports.

Corrected posture: AuthDish should not rebuild Poolette functionality from scratch. AuthDish should absorb/adapt Poolette as the AI API provider/router layer while replacing Poolette’s weaker provider-secret custody paths with AuthDish’s Bitwarden/Proton Pass/Keychain-backed authority.

## Plan artifact pattern

If a plan was already written before discovering maturity, write a short addendum under `.hermes/plans/` and patch the original plan header to point to it. The addendum should include:

- Evidence checked.
- Test commands and outputs.
- What the existing project already has.
- What should be reused versus replaced.
- Corrections to the original task sequence.
- Risks/open questions.
