# Contextual spelling guards for regional legal copy

Session learning from first real Regionaliser/localiser use on Vibelaw Australian English copy.

Observed false positives:

- `practice areas` was flagged or rewritten as if `practice` were the verb needing AU/UK `practise`.
- `check defences` was flagged or rewritten as if `check` meant the banking noun `cheque`.

Correct handling:

- `practice` remains `practice` for noun compounds: `practice areas`, `practice group`, `practice management`, `practice note`, `practice direction`.
- `practice` only becomes `practise` in high-confidence verb contexts: `practise law`, `practise medicine`, `practise as ...`, `practise in ...`.
- `check` remains `check` for verify/test senses: `check defences`, `check whether`, `check the status`, `check against`.
- `check` only becomes `cheque` in high-confidence banking-instrument contexts: `bank cheque`, `blank cheque`, `cheque book`, `cheque deposit`, `cheque payment`.
- `license` can become noun `licence` in standalone headings/labels and noun compounds; likely verb contexts stay `license`.

Implementation pattern:

1. Do not treat noun/verb or sense-dependent spelling rows as ordinary global replacement pairs.
2. Intercept guarded rules before generic spelling replacement.
3. Use deterministic allow/block context windows first; prefer no change over a plausible wrong change.
4. Add regression tests for both the false positive and a high-confidence positive case.
5. Document the conservative behaviour in README/help text so future users know why some ambiguous cases are skipped.

Optional Stanza upgrade path:

- Keep Stanza optional, never required for the default rewrite path.
- If available, use `tokenize,pos,lemma,depparse,ner` as a confidence booster/protection layer:
  - POS/dependency can distinguish noun vs verb for `practice/practise` and `license/licence`.
  - NER can protect organisations, products, places, and names from being treated as non-baseline regional tokens.
- Stanza should only increase confidence for a guarded change; it should not force uncertain rewrites.
