# Current profile colour doctrine

Session-derived working map for the Swarm Deck / Hermes profile legend. Direct newer user corrections override this file.

## Global rules

- Group the legend by department.
- Keep red free for board/status/warning indicators wherever possible.
- Badge backgrounds should be transparent.
- Badge text/icon colour should match profile highlight.
- Test/retired accounts are grey/excluded from the main legend.

## Excluded / retired / test

- `arch`: deleted/retired, created in error; do not include in the main legend.
- `seek-t002`: test, grey, excluded.
- `schitzo`: test, grey, excluded.
- `proofreader`: test, grey, excluded.
- `testy`: test, grey, excluded.

## Ops / SOOP

- `soop`: main org SOOP; strong yellow/amber, e.g. `#F6E14A` or `rgb(255,215,80)`.
- `seek`: Ops; white/current shell, e.g. `#F5F5F5`.
- `scout`: Ops/recon; blue-white/cyan-white, e.g. `#DCF5FF`.
- `minim`: Ops; yellow-white/warm-white, e.g. `#FFFADC`.
- `mia`: Ops/local helper; soft warm-white or pink-white, e.g. `#FFEEF5`.
- `runner`: Ops execution runner; grey-white/light neutral, e.g. `#EBEBEB`.
- `zsoop`: Z bridge/coordinator; SOOP-like with Z blue/white accent.

## Dev / Build

Use blue/cyan range.

- `soop-dev`: department SOOP; blue/cyan, e.g. `#5AC8FF`.
- `builder`: blue/cyan, e.g. `#06B6D4`.
- `glmbuild`: bright cyan/light blue, e.g. `#50C8FF`.
- `architect`: Dev architecture; blue range, not amber/yellow.
- `perfeng`: Dev performance engineer; blue range, not amber/yellow.

## Design

Use pink/magenta. `swiftui` is design/dev bridge, so it may sit between design pink and dev blue.

- `soop-design`: `#FF5FE6` or nearby.
- `designer`: pink/magenta.
- `animator`: pink/magenta, e.g. `#FF5FD2`.
- `swiftui`: design/dev bridge; choose a hue between magenta and blue if useful.

## Eval / QA

Use teal / blue-green. Anchor: `#0D8186`.

- `soop-eval`: teal/blue-green.
- `qa-eval`: teal/blue-green.
- `agent-eval`: teal-blue / blue-green nearby.
- `browserqa`: light blue / cyan-teal, e.g. `#78D2FF`.
- `zqa-eval`: SSH bridge to Z-side QA eval; teal/blue-green, visually tied to Eval and Z bridge if needed.

## Marketing

Use dark blue. Anchor: `#052167`.

- `soop-marketing`: dark blue family.
- `marketing`: dark blue family around `#052167`.

Note: additional marketing profiles may exist as org specs under `/Users/max/org/departments/marketing/profiles/` without being active Hermes profiles. Check both org specs and `~/.hermes/profiles`.

## Knowledge

Use green / soft green.

- `soop-know`: soft bright green, e.g. `#64FF8C`.
- `knowall`: green, e.g. `#78FF9B`.
- `know-skill`: green.
- `research`: green.
- `noel-hand`: soft knowledge green, e.g. `#AAE6B4`.
- `knall`: Knowledge; green/approval adjacent, not Eval unless reassigned.

## Security / Legal

- `soop-sec`: dark red/security slate, avoiding bright warning red.
- `macsec`: dark red/security slate.
- `dennis`: legal/knowledge warm tan, e.g. `#D2AA6E`.
- `denuto`: legal/knowledge warm tan/brown, e.g. `#BE9664`.
