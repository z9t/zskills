# Regionaliser locale marker datasets (2026-05)

Session pattern: expanding Regionaliser source-locale detection from AU-only to AU/US/UK/CA.

## Durable lesson

For subnational locale detection, add explicit `locale_markers.csv` datasets per country instead of mixing city/state/province markers into generic vocabulary or cultural-reference tables. Treat every row as textual evidence, not identity or location proof.

## Useful marker classes

High-signal examples that worked well:
- transport cards and systems: OMNY, Clipper, CharlieCard, Oyster, Saltirecard, Presto, ORCA, Ventra, Opal, Myki
- transit/road agencies and networks: BART, Muni, LIRR, TfL, ScotRail, CalMac, TTC, STM, TransLink, SEPTA, Metra
- public/admin institutions: RMV, Senedd, Stormont, LCBO, SAQ, MPI, SGI, ICBC, Qulliq Energy
- locally bounded retailers/utilities: H-E-B, Jewel, Fred Meyer, Northwestel
- local food/order terms when geographically bounded: hoagie, parmo, donair sauce, touton, breakfast taco
- commute/road phrases: down the shore, the 401, the Perimeter, Plus 15
- region-specific education/sport/civic terms: Highers, CEGEP, Rider game, Permanent Fund Dividend

Lower-signal examples:
- big city names by themselves
- national spelling alone
- iconic tourist words or globally famous landmarks
- slang that has diffused online

## Data-shape notes

A practical row shape is:
- marker
- category/scope
- locale labels
- weight
- meaning
- notes
- caution

Keep marker rows concise and explainable. Use caution fields for ambiguous terms, multi-city systems, tourist-famous terms, and terms that can appear in copied/news/travel text.

## Verification pattern

After adding locale marker files:
1. Run project validation.
2. Rebuild the local DB for all touched regions, not only the new one.
3. Rebuild generated skills/output for all touched regions.
4. Add or update tests for each new country.
5. Smoke-test `--detect-locale --locale-region <country>` with one compact, high-signal sentence per country.
6. Report row counts and one or two evidence examples per country.

Example smoke prompts used:
- US/SF Bay Area: “Clipper card … BART and Muni”
- UK/London: “Oyster card … Tube … ULEZ … borough”
- CA/Ontario: “Presto card … TTC … LCBO … 401”

## Pitfalls

- Do not force certainty from a short sentence; prefer `unknown` or low confidence for mixed/generic input.
- Do not make locale detection sound like demographic identity detection.
- Do not use accent parody, outsider tourist clichés, or identity assumptions as markers.
- Do not broaden a prompt-file task into unrelated region expansion unless the task explicitly asks for it or the source file requires it.
