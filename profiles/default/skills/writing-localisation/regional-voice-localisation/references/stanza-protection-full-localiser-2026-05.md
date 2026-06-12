# Optional Stanza Protection for Full Regional Localisers — 2026-05

Session learning from Regionaliser/localiser after real AU legal-copy testing.

## Problem

Deterministic regional spelling rules are safer than model rewrites, but some terms need syntactic or named-entity protection:

- `practice areas` is a noun compound and must not become `practise areas`.
- `check defences` means verify/review and must not become `cheque defences`.
- Brand/org/person/place names can contain words that look like spelling targets, e.g. `License Group`.

## Pattern

Keep the default and lite path deterministic and dependency-light. Put heavier NLP in the full skill only, behind an explicit preference toggle.

Recommended controls:

```bash
# per command
regionalise --region au --stanza --json "License Group liked the color."
regionalise --region au --no-stanza --json "License Group liked the color."

# session/profile default
export REGIONALISER_USE_STANZA=1
unset REGIONALISER_USE_STANZA
```

## Implementation shape

1. Add a boolean option such as `use_stanza` to the engine/API schema.
2. Add CLI flags `--stanza` and `--no-stanza`, with an env default such as `REGIONALISER_USE_STANZA`.
3. When enabled for rewrite/analyse, run Stanza NER and collect protected character spans.
4. Pass protected spans through all replacement functions, including contextual spelling guards.
5. For baseline/analyse mode, remove protected named-entity tokens from non-baseline candidate output.
6. If Stanza or models are unavailable, do not fail normal rewrite/analyse. Return deterministic output plus an explanatory setup note.
7. Keep explicit `--ner` extraction strict: it may fail with setup guidance because the user explicitly asked for NER output.

## Test cases to add

- Mock Stanza so tests do not require installed models.
- Named entity protection: `License Group liked the color.` with entity span over `License Group` should preserve `License Group` while still changing `color` → `colour` for AU.
- Analyse protection: `Qantas mentioned smoko.` with `Qantas` as ORG should omit `Qantas` from non-baseline candidates while preserving `smoko`.
- Missing Stanza smoke: `--stanza` should still complete with deterministic output and a setup note.
- `--no-stanza` should override env defaults.

## Guardrail

Stanza should raise confidence or protect spans. It should not force uncertain rewrites. If POS/dependency parsing is added later for noun/verb splits, it should only expand high-confidence cases and preserve the "prefer no change over false positive" rule.
