---
name: regional-voice-localisation
description: Build or revise regional voice, dialect, and localisation resources without flattening locals into tourist tropes. Use for country/region English skills, vernacular lexicons, false friends, cultural references, spelling/register guides, and prompt-writing localisation data.
---

# Regional Voice Localisation

Reference: `references/layered-profiles-corpus-mining.md` captures the Localiser pattern for user-created layered profiles and transcript/subtitle/YouTube corpus mining into reviewable lexicon scaffolds.

Use this skill when the task is to create, expand, audit, or convert regional language material for a prompt skill, style guide, localisation dataset, or country-specific writing assistant.

Typical triggers:
- "make this sound Australian / American / British / Canadian / local"
- regional English skill files or prompt packs
- vocabulary, spelling, register, sociolect, cultural reference, or false-friend CSVs
- warnings about avoiding stereotypes, parody, tourist phrases, or foreign tropes
- requests to build regional writing data for another generator

## Core principle

Treat regional voice as a layered system, not a grab-bag of slang.

A good regional resource separates:
1. Standard national spelling and grammar conventions.
2. Everyday vocabulary and false friends.
3. Register differences: formal, workplace, casual, online, taboo, intimate.
4. Geography: capital city, large city, suburb, regional centre, rural, remote.
5. Generation: older, middle-aged, young adult, teen/internet.
6. Class, ethnic, migration, Indigenous, professional, and fandom/community sociolects where appropriate.
7. Cultural references locals actually use.
8. Foreign stereotypes and what to use instead.

## Required workflow

1. Read the source prompt or existing skill/data contract first.
   - Identify exact output files, schemas, or sections expected.
   - Do not broaden scope beyond the requested regions/files unless asked.

2. Inventory the existing data shape.
   - Note schemas and row counts per file.
   - Preserve existing columns unless there is a clear renderer/build need.
   - If adding a new file type, update the renderer/build contract and validation path too.

3. Research before expanding.
   - Use local sources where possible: dictionaries, style guides, government/public media, regional explainers, corpora, or local commentary.
   - Include "how foreigners get this wrong" sources/discussion when stereotype avoidance is part of the task.
   - Save concise source notes beside the regional data when the project has no citation mechanism.

4. Populate by dimension, not by vibes.
   For each region, cover at minimum:
   - vocabulary / lexicon
   - spelling and punctuation
   - registers
   - regions and urban-rural splits
   - generations
   - sociolects
   - false friends
   - cultural references
   - foreign tropes / anti-tropes

5. Add anti-trope safeguards explicitly.
   Each stereotype entry should distinguish:
   - what outsiders project
   - why it is false or incomplete
   - what a real local signal looks like
   - what to use instead

6. If the user asks for runnable regionalisation, add a local CLI/API layer.
   - Prefer a deterministic baseline first: CSV data → local SQLite or equivalent DB → CLI/API.
   - CLI should accept argv text or stdin, support `--output` and `--json`, and expose region/register/generation/subregion/class/setting/density options.
   - Python API should call the same engine the CLI uses; generated skills can use or recommend that API as the first pass.
   - Keep automatic edits conservative: spelling, vocabulary, safe register shifts, and restrained lexicon seasoning. Leave class/sociolect/subregion judgement to the skill tables unless data supports safe deterministic changes.
   - Basic/local mode must not call AI services.

7. If the user asks for source-region detection, implement it as evidence scoring, not certainty.
   - Add an explicit detection marker dataset if needed, e.g. landmarks, institutions, transport cards, retail chains, government acronyms, and cultural markers.
   - Score multiple signal classes: detection markers, local vocabulary, spelling conventions, lexicon terms, false friends, cultural references, and optional subnational locale markers.
   - For city/state/province detection, use a separate locale marker dataset (for example `locale_markers.csv`) with marker, scope/category, locale labels, weight, meaning, notes, and caution fields; treat transport cards, admin services, food-name variants, sport-code terms, and local institutions as evidence, not proof.
   - If adding sports-cultural context, keep it in a separate reviewable dataset such as `sports_locality.csv` with locale, rank, sport, code, team, league, current_players, notable_historic_players, notes, caution, and sources. Expose it via an explicit flag/API such as `--sports` rather than silently injecting allegiance into rewrites.
   - For deeper locality context, add daily-life systems and media/reference ecology as separate datasets such as `institutional_context.csv` and `media_reference_ecology.csv`. These should map services, utilities, schools/exams, health systems, local media, weather/emergency sources, and civic references; expose them via an explicit flag/API such as `--context`.
   - For country-level cultural references by generation, use a separate reviewable dataset such as `cultural_quote_references.csv` with locale, generation, reference_type, reference, era, quote_fragments, how_used, avoid_when, caution, and sources. Keep quote fragments short; treat them as reference handles/evidence, not permission to reproduce long copyrighted passages. Expose them via an explicit flag/API such as `--culture` or through context output.
   - Return structured candidates with scores, confidence, evidence rows, and caution notes.
   - Keep confidence conservative for short/generic/mixed text; prefer `unknown` over a forced guess.
   - Detection mode must also be local and deterministic in the basic version.

8. If the user asks for baseline diffing or learned lexicons, add install-time baseline support.
   - Do not vendor a huge dictionary by default; provide an installer that uses a system dictionary or a user-supplied/downloaded plain-text wordlist.
   - Store baseline words in the local DB so analyse/diff mode can flag non-baseline tokens.
   - Treat flagged words as candidates only: names, typos, transcription artefacts, domain jargon, and slang all appear as non-baseline.
   - For custom packs, generate reviewable lexicon/detection marker scaffolds from examples, then require rebuild/import before using them for detection.
   - Basic implementation can use deterministic tokenisation/SQLite; optional NLP dependencies are future enhancers, not required for the first pass.

9. If the user asks for new person/group/locality profiles, model them as layered packs.
   - Add a profile scaffold with `manifest.json`, `data/lexicon.csv`, `data/detection_markers.csv`, `data/phrases.csv`, and `sources/README.md`.
   - Require exactly one parent: `parent_region` for a country/root layer, or `parent_profile` for a narrower child layer.
   - Store layer metadata such as `profile_code`, `parent_region`, `parent_profile`, and `layer_depth`; load profiles into the DB so profile codes can be selected like region codes.
   - Country/root layers may have narrower variants on top; narrow profiles must not automatically generalise back upward.
   - Validate profile schemas and require rebuild/import before detection uses the new layer.

10. If the user asks to mine YouTube, movie subtitles, or transcripts, create reviewable candidates only.
   - Accept `.srt`, `.vtt`, `.txt`, simple transcript `.json`, and YouTube URLs where transcripts are public.
   - Prefer `youtube-transcript-api` for YouTube transcripts; fall back to `yt-dlp` subtitle extraction when available.
   - Strip cue numbers, timestamps, VTT/SRT metadata, and markup before analysis.
   - Diff against the baseline and known regional data; write high-frequency non-baseline terms as candidate lexicon/detection rows with source counts.
   - Treat ASR errors, names, brands, typos, fandom terms, one-off jokes, and domain jargon as candidates requiring human review, not finished dialect facts.
   - Document the corpus and review status in `sources/README.md`.

11. Validate and build.
   - Run the project validator.
   - Run the renderer/build step for all touched regions.
   - If a CLI/API was added, build the local DB and run unit tests plus at least one smoke transform.
   - Inspect generated output for the new sections, not just exit codes.

12. Report compactly.
   - State changed files/regions.
   - Give row counts or comparable coverage numbers.
   - State validation/build commands run.
   - Mention whether you committed.

## Data design guidance

When adding a CLI/API, treat it as a thin deterministic layer over the data contract, not a replacement for judgement. Store row data in a local DB or similarly queryable format, expose the same engine through CLI and Python, and make transformations explainable via structured `changes`/`notes` output.

When adding detection, make the data contract explicit. A useful `detection_markers.csv` shape is:

- marker
- type
- weight
- notes

Prefer high-weight markers for local institutions, transport cards, tax/health agencies, retail chains, and specific admin terms; keep major city names low-weight because they are often mentioned by outsiders too.

Prefer structured CSV/JSON fields that force nuance. Example lexicon columns:

- term
- category
- register
- region_or_group
- meaning
- usage_notes
- avoid_when

For anti-trope data, prefer fields like:

- trope
- outsider_assumption
- why_false_or_incomplete
- real_local_signal
- better_alternative

For urban/rural data, avoid a binary city-vs-country split. Use at least:

- capital / global city
- large city
- suburban
- regional centre
- rural
- remote

## Pitfalls

- Do not assume NLP is necessary for the baseline. Start with deterministic tokenisation + wordlist diff + known evidence scoring; add optional NLP such as Stanford Stanza NER, spaCy, wordfreq, or fastText only when there is a measured need.
- Treat context-sensitive spelling pairs as guarded rules, not global substitutions. `practice/practise`, `license/licence`, and `check/cheque` need noun/verb or sense checks; prefer no change over false positives such as `practice areas` → `practise areas` or `check defences` → `cheque defences`. Add regression tests for both protected false positives and high-confidence positive contexts. See `references/contextual-spelling-guards-2026-05.md`.
- Put heavyweight NLP protection in the full localiser, not the light skill, and make it preference-toggleable. A good Stanza pattern is `--stanza`/`--no-stanza` plus an env default such as `LOCALISER_USE_STANZA` (legacy `REGIONALISER_USE_STANZA` may remain as a backward-compatible alias); use NER to protect named-entity spans from rewrite/analyse false positives, and if Stanza/models are unavailable, complete deterministic rewrite/analyse with a setup note rather than failing. See `references/stanza-protection-full-localiser-2026-05.md`.
- When exposing a localisation/regionalisation engine to agents, add a shared JSON-friendly handler/schema layer first, then wrap it with thin surfaces: CLI, Hermes plugin tools, and a lightweight stdio MCP server. Keep optional NLP dependencies optional, and have plugin/MCP handlers return JSON strings with actionable setup errors rather than raising. Keep NLP dependencies optional and provide explicit install/model-download commands.
- For agent distribution, keep canonical full `localiser` in the rich repo/library, but split `localiser-light` into a standalone repo/package when the user wants broad public install of only the compact dependency-free capability. Bundle the lite skill with the package and expose `localiser-light install-skill --all`; keep Stanza/cultural/context datasets in the full localiser. Use Australian/British spelling consistently for this project family (`localiser`, not `localizer`) and verify repo/path spelling before acting. See `references/localiser-light-standalone-distribution-2026-05.md`.
- Clean stale generated region-skill copies out of legal/project folders so future agents do not edit the wrong source.
- Do not make detect mode overconfident. A text can mention Toronto, London, Sydney, or New York without being written by a local.
- Do not treat a region detector as identity detection. It detects textual signals, not the writer's nationality, ethnicity, or location.
- Do not let a deterministic CLI pretend to solve all voice nuance. It is a baseline for spelling/vocabulary/register, not a full social model.
- Do not auto-insert class, rural, minority, or sociolect markers just because the CLI has a flag. Use those flags to select safe data and notes unless the substitution is clearly warranted.
- Do not make slang the whole voice. Most convincing regional writing is restraint plus a few precise signals.
- Do not overuse iconic words locals associate with advertising, tourists, parody, or dated media.
- Do not treat one city, class, generation, or ethnicity as the whole country.
- Do not use Indigenous, minority, or AAVE-adjacent terms as generic national colour unless the context and speaker warrant it.
- Do not invent plausible-looking vernacular. If unsure, mark as avoid or leave out.
- Do not add a new data file without updating build/render scripts and validation.

## Verification checklist

Before final:
- All touched data files parse.
- Row counts are non-zero and materially expanded where requested.
- Generated skill/output includes any new section names.
- Anti-trope entries provide alternatives, not just prohibitions.
- Sources/notes exist for claims that may be challenged.

## References

- `references/regionaliser-au-us-uk-ca-2026-05.md` — session note from expanding AU/US/UK/CA Regionaliser datasets with vernacular lexicons and anti-trope safeguards.
- `references/regionaliser-local-cli-api-2026-05.md` — session note on adding a deterministic local CLI/API over Regionaliser CSV/SQLite data, including option shape and verification checklist.
- `references/regionaliser-locale-markers-2026-05.md` — session note on adding subnational locale marker datasets for source-locale detection across AU/US/UK/CA.
- `references/regionaliser-agent-distribution-2026-05.md` — session note on packaging Regionaliser for agents with canonical `localiser`/`localiser-light` skills, Hermes plugin, MCP server, SkillMD publishing, profile install matrix, and stale-copy cleanup.
- `references/contextual-spelling-guards-2026-05.md` — session note on protecting regional spelling rewrites from legal-copy false positives such as `practice areas` and `check defences`, with an optional Stanza confidence-booster path.
- `references/stanza-protection-full-localiser-2026-05.md` — session note on adding preference-toggleable Stanza NER protection to the full localiser while keeping lite/default deterministic paths safe.
- `references/localiser-light-standalone-distribution-2026-05.md` — session note on splitting `localiser-light` into a standalone dependency-free package/repo with one-command install and bundled agent skill.
- `references/layered-profiles-corpus-mining-2026-05.md` — session note on adding layered profile packs for person/group/locality/corpus varieties, plus transcript/subtitle/YouTube mining into reviewable lexicon candidates.
