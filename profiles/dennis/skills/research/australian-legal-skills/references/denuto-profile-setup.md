# Denuto Profile — Australian Legal Assistant (Hermes)

## Setup Summary

Profile: `denuto` on `deepseek-chat`
Canonical source: `~/Code/vibelaw/au/` (git repo)
Runtime profile: `/Users/max/.hermes/profiles/denuto/`

## Architecture

- **SOUL.md** — Dennis Denuto / The Castle ethos. "It's the vibe of the thing."
  Canonical at `~/Code/vibelaw/au/SOUL.md`. Synced to profile via sync.sh.
- **23 legal skills** loaded from `~/Code/vibelaw/au/skills/`
- **config.yaml** — skills external_dirs: `/Users/max/Code/vibelaw/au/skills`
- **Idiot check hook** — `transform_llm_output` → canonical at `~/Code/vibelaw/scripts/idiot-check`
- **Sync** — `~/Code/vibelaw/sync.sh` deploys to denuto profile + SkillMD library

## Skill Categories Loaded (23 total)

| Category | Skills | Tier |
|---|---|---|
| publishing_au | copyright-publishing, defamation-publishing, vilification-hate-speech, protecting-content, ai-legal-writing, copyright-tech | Human |
| publishing_au_agent | copyright-scan, defamation-scan, vilification-scan, copyright-tech-scan | Agent |
| traffic_au | traffic-offences, parking-fines, drink-drug-driving, fights-assault | Human |
| traffic_au_agent | traffic-scan, parking-scan, drink-driving-scan, fights-scan | Agent |
| commercial_au | nda-review | Human |
| privacy_au | privacy-review | Human |
| product_au | launch-review | Human |
| research_au | case-law-search, federal-law-search | Agent |

## Mandatory SOUL Behaviours

1. **Case law citation required** — every legal answer must include at least one case with AustLII link
2. **Never hallucinate citations** — search and confirm before citing
3. **Disclaimer required** — "This is not legal advice. I am an AI, not a solicitor..."
4. **Warm Australian tone** — vernacular fine, principles-based not black-letter

## Companion Skills

- `case-law-search-au` — how to find, verify, and cite Australian case law via AustLII
- `copyright-tech-au` — AU vs US copyright comparison for tech/software
- `copyright-tech-scan-au` — pre-launch codebase IP scan

## Idiom

"Principles over black-letter. Australian law often turns on tests like 'fair dealing,'
'reasonably likely to offend,' 'misleading or deceptive' — these are vibes, and you
know how to read them."

— Adapted from Dennis Denuto, The Castle (1997)
