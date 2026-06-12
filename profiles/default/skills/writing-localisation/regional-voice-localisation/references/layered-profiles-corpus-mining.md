# Layered profiles and corpus mining for Localiser

Use this when a user wants to add a new region, locality, group, speaker type, show, movie, or YouTube/subtitle corpus as a layer rather than editing country data directly.

Layering model:

- `parent_region`: country/root layer such as `au`, `us`, `uk`, `ca`.
- `parent_profile`: narrower profile layered on top of another reviewed profile.
- Country/root layers may be inherited by narrower local/group profiles.
- Narrow profiles do not automatically generalise upward.

CLI pattern:

```sh
python3 core/scripts/localise.py --profile-create "Western Sydney" --parent-region au
python3 core/scripts/localise.py --profile-create "Remote Oka Crew Teens" --parent-profile remote-oka-crew
```

Corpus mining pattern:

```sh
python3 core/scripts/localise.py \
  --profile-mine "Remote Oka Crew" \
  --parent-region au \
  --source ./episode1.srt \
  --source "https://www.youtube.com/watch?v=VIDEO_ID" \
  --min-count 3
```

Accepted source types:

- `.srt`, `.vtt`, `.txt`, simple `.json`
- YouTube URLs via transcript APIs / yt-dlp fallback when available

Review rules:

- Mined output is candidate scaffolding, not trusted dictionary truth.
- Remove names, brands, typos, ASR/OCR artefacts, one-off jokes, and quoted-only fragments before promoting.
- Keep source/as-of/context fields so future agents can audit why a term entered a profile.
- Rebuild DB after profile edits before using profile codes in detection/localisation.
