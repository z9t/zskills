# Layered Localiser Profiles and Corpus Mining — 2026-05

Session learning: the full Localiser needs a reusable way to add language varieties for countries, localities, groups, shows, movie subtitle corpora, YouTube creators, workplaces, fandoms, or other text communities without flattening everything into one country dictionary.

## Durable pattern

Use layered profile packs, not one-off generated skills.

Each profile should be a reviewable directory:

```text
profiles/<slug>/
  manifest.json
  data/lexicon.csv
  data/detection_markers.csv
  data/phrases.csv
  sources/README.md
```

The manifest should declare exactly one parent:

- `parent_region`: for a country/root layer such as `au`, `us`, `uk`, `ca`.
- `parent_profile`: for a narrower child layer on top of an existing profile.

Recommended manifest fields:

```json
{
  "profile_code": "western-sydney-teens",
  "name": "Western Sydney Teens",
  "description": "Reviewed candidate profile; do not generalise upward without evidence.",
  "parent_region": "au",
  "parent_profile": null,
  "layer_depth": 0,
  "status": "draft",
  "created_from": "manual|corpus-mined",
  "review_required": true
}
```

Layer rule: a broad country/root profile may have narrower variants layered on top; a narrow profile must not automatically generalise back to the country or parent profile.

## CLI/API surface that worked

Create empty scaffold:

```bash
python3 core/scripts/localise.py --profile-create "Western Sydney" --parent-region au
```

Create narrower child:

```bash
python3 core/scripts/localise.py --profile-create "Western Sydney Teens" --parent-profile western-sydney
```

Mine candidates from a corpus:

```bash
python3 core/scripts/localise.py \
  --profile-mine "Remote Oka Crew" \
  --parent-region au \
  --source ./episode1.srt \
  --source "https://www.youtube.com/watch?v=VIDEO_ID" \
  --min-count 3
```

Rebuild so profile codes become selectable:

```bash
python3 core/scripts/build_db.py --regions au,us,uk,ca --profiles-dir profiles
python3 core/scripts/localise.py --detect --regions remote-oka-crew --json "ridgydidge smoko"
```

Expose the same operations through plugin/MCP handlers such as:

- `localiser_create_layered_profile`
- `localiser_mine_layered_profile`

## Transcript/subtitle ingestion

Accept local files:

- `.srt`
- `.vtt`
- `.txt`
- simple transcript `.json`

For YouTube URLs:

1. Try `youtube-transcript-api` first.
2. Fall back to `yt-dlp --skip-download --write-auto-subs --write-subs --sub-lang en --sub-format vtt` when available.
3. If transcripts are unavailable/disabled, ask for downloaded subtitles or text files.

Strip before mining:

- cue numbers
- timestamp lines
- `WEBVTT` headers
- NOTE/STYLE/REGION blocks
- markup tags

## Review contract

Mined terms are candidates only. Before trusting them:

1. Remove names, brands, ASR errors, OCR artefacts, typos, fandom-only one-off jokes, and domain jargon.
2. Fill in meanings and usage notes manually.
3. Keep detection weights conservative.
4. Record corpus/source notes and review status in `sources/README.md`.
5. Add tests that mined profiles can be built into the DB and detected by profile code.

## Verification pattern

Run at least:

```bash
python3 -m py_compile core/localiser/*.py core/scripts/*.py
python3 core/scripts/validate.py
python3 core/scripts/build_db.py --regions au,us,uk,ca
python3 -m unittest discover -s tests -q
```

Also smoke-test that plugin/MCP schemas include the profile tools and that updated `localiser`/`localiser-light` skills were reinstalled/published wherever the project maintains them.
