# Security Knowledge-Base Research Prompt Packs

Session lesson: when building knowledge bases for Security specialist profiles, create one self-contained fresh-agent prompt per profile and place the prompt pack under `/Users/max/know`, with any org folder pointing back by symlink if needed.

## Trigger

Use when Max asks for Security profile/domain research, NotebookLM source packs, sci papers, DEF CON/Black Hat/security-conference talks, books/tomes, forums, or red/blue profile knowledge bases.

## Prompt pack shape

For each Security profile, the prompt should require:

- source folder under `/Users/max/know/org/departments/security/knowledge-bases/<profile>/`
- NotebookLM notebook or import plan
- `sources/source-manifest.csv`
- `sources/papers/`, `sources/talks/`, `sources/books/`, `sources/forums/`, `sources/tools/`
- `docs/area-of-responsibility.md`
- `docs/red-team.md`
- `docs/blue-team.md`
- `docs/SOUL.md`
- `docs/skill-loadout-suggestions.md`
- `docs/research-report.md`
- `docs/battle-report-fixtures.md`

## Source classes to require

- scientific papers / arXiv / Semantic Scholar / IEEE / ACM / USENIX / NDSS / IEEE S&P / CCS / ACSAC / RAID / WOOT / DFRWS as relevant
- security conferences: DEF CON, Black Hat, REcon, OffensiveCon, HITB, CanSecWest, Pwn2Own, BlueHat, Troopers, SANS Summits, FIRST, Virus Bulletin, Botconf, DFRWS, BSides, CCC, ZeroNights, Infiltrate, and profile-specific venues
- textbooks and ageless tomes
- official docs, GitHub repos, plugins, labs, CTF/war-game material
- legally accessible read-only forum/adversarial-community OSINT: Reddit, r/ReverseEngineering, r/netsec, r/blueteamsec, r/DFIR, public BreachForums/BreachForum snippets/indexes, Hack Forums-style public pages, etc.

## Required doctrine

Prompts should preserve active Red-vs-Blue Security doctrine and Eval authority:

- Red Team skills and Blue Team skills should both be explicit.
- Eval (`soop-eval` / `qa-eval`) scores battle reports, identifies holes, and drives skill refinement.
- The worker must not perform live attacks, interact with criminal forums, download stolen data, or retrieve malware for this knowledge-base task.

## Roster used in the 2026-06-12 pack

- `soop-sec`
- `macsec`
- `sec-re`
- `sec-mobile`
- `sec-firmware`
- `sec-forensics`
- `sec-osint`
- `sec-appsec`
- `sec-webapp`
- `sec-social-honeypot`
- `sec-rf-netops`
- `sec-js-php-api`

Canonical prompt-pack directory created in that session:
`/Users/max/know/org/departments/security/knowledge-base-research-prompts/`
