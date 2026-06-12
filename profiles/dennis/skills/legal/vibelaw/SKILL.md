---
name: vibelaw
description: Build, deploy, and extend the VibeLaw Australian legal skills package — Hermes profiles, two-tier skills, plugins, utilities, gap analysis, and search capabilities against US legal packages. Currently 25 skills across 7 practice areas.
---

# VibeLaw — Australian Legal Skills Package

## What it is

A self-contained git repo at `~/Code/vibelaw/` containing 25 Australian legal
skills across 7 practice areas, a Hermes profile (dennis), plugins, scripts,
and gap analysis against the `anthropics/claude-for-legal` US package (151 skills).

Canonical source of truth. Synced to the denuto Hermes profile and the SkillMD
library via `sync.sh`.

## Package structure

```
~/Code/vibelaw/
├── au/skills/              # 25 SKILL.md files (canonical copies)
│   ├── publishing_au/      # copyright, defamation, vilification, content protection, copyright-tech
│   ├── publishing_au_agent/# copyright-scan, defamation-scan, vilification-scan, copyright-tech-scan
│   ├── traffic_au/         # offences, parking, drink-driving, fights
│   ├── traffic_au_agent/   # traffic-scan, parking-scan, drink-driving-scan, fights-scan
│   ├── commercial_au/      # nda-review
│   ├── privacy_au/         # privacy-review
│   ├── product_au/         # launch-review
│   ├── research_au/        # case-law-search, federal-law-search, legal-search
│   └── research_au_agent/  # session-deep-parse
├── au/reference/           # Structured legal reference library (8 files, split by practice area)
│   ├── README.md                         # Index + usage notes
│   ├── AUSTRALIAN_LEGAL_REFERENCE.md     # Comprehensive overview (kept as all-in-one reference)
│   ├── BUSINESS_COMMERCIAL.md            # Corps Act, ACL, contracts, unconscionable conduct
│   ├── INTERNET_DIGITAL_PRIVACY.md       # Privacy Act, spam, online safety, defamation
│   ├── INTELLECTUAL_PROPERTY.md          # Copyright (fair dealing), TM, patents, designs
│   ├── EMPLOYMENT_WORKPLACE.md           # Fair Work, unfair dismissal, WHS, superannuation
│   ├── PERSONAL_INJURY_NEGLIGENCE.md     # Council liability, footpath/pothole, public authority
│   ├── AUSTRALIAN_CASE_CITATIONS.md      # 26 foundational HCA cases across 5 vectors
│   ├── COURT_HIERARCHY.md                # Federal + state courts, citation format, abbreviations
│   └── LEGAL_RESEARCH_GUIDE.md           # Research methodology, sources, LawCite, search tips
├── au/SOUL.md              # dennis profile personality (references the library)
├── dennis/                 # Concept doc — what dennis is, services, capabilities
│   └── README.md
├── scripts/                # comcourts-search, firecrawl-extract, legal-search, ner-id, ner-digest, sentiment-id, dep-id, coref-id, deep-digest, session-close-hook
├── docs/                   # US-AU-GAP-ANALYSIS.md, expansion-prompts.md, prompt-au-english-skill.md
├── .hermes/plans/          # Implementation plans
│   ├── 2026-05-20_131500-self-contained-session-mgmt.md  # Phase 1+2 session management
│   └── 2026-05-20_134500-context-engine-parallel-build.md # Context engine 5-lane build
├── sync.sh                 # rsync to denuto profile + skillmd library
├── install.sh              # One-click dependency installer (stanza, openai, plugins, profile)
├── README.md
└── .git/
```

External build: `~/Code/context-engine-vibelaw/` — prompts for 5 parallel agent lanes building a custom Hermes context engine.

## Two-tier architecture

**Human-facing** (`*_au/skills/`) — explains the law, context, and options.
Educational reference with AustLII case citations. For humans reading before
they act.

**Agent-facing** (`*_au_agent/skills/`) — scanning protocols, checklists,
risk flags. What the AI should actually DO. Every agent skill includes the
mandatory disclaimer: "This is not legal advice. AI is not a solicitor.
Cannot be held liable."

## Dennis profile

Hermes profile at `dennis` — loads skills from `~/Code/vibelaw/au/skills/`.
Model: deepseek-chat (configurable).

**Naming convention:** Use first names — **Dennis** (Dennis Denuto, the incompetent
solicitor from The Castle) and **Lawrence** (Lawrence Hammill QC, played by Bud
Tingwell — the retired barrister who represents the Kerrigans pro bono and wins
in the High Court). The profile is named `dennis` but described as "More Lawrence
than Dennis — the QC who shows up when it counts, vibe intact." This convention
applies across README, SOUL, dennis/README, and any public-facing descriptions.

SOUL: opens with the Lawrence/Dennis framing, then "It's the vibe of the thing,
your Honour."

Hooks:
- `pre_llm_call` — injects citation rules + gentle "not a lawyer" nudge
- `transform_llm_output` — idiot-check: defamation, citations, unsupported claims
- `on_session_reset` — clears injected context

## Plugins

### idiot-check
At `~/.hermes/plugins/idiot-check/` — context-aware output validation.

Files:
- `plugin.yaml` — manifest
- `__init__.py` — registers hooks: pre_llm_call, transform_llm_output, on_session_reset
- `checks.py` — all check logic (context detection, defamation, citations, claims)
- `test_idiot_check.py` — 31 tests

Key design decisions:
- `pre_llm_call` injects context once per session (not every turn)
- Citation check skips citations with nearby AustLII links
- Legal context detection: ≥2 regex signal matches
- NER via Stanza for person/org detection (with regex fallback)

### localiser
At `~/.hermes/plugins/localiser/` — AU English regionalisation via Localiser
(github.com/z9t/localiser). Installed automatically by `install.sh` and
Dockerfile. Provides tools: `localiser_regionalise_text`, `localiser_detect_region`,
`localiser_detect_locale`, `localiser_cultural_context`, `localiser_sports_context`,
`localiser_named_entities`.

Enabled alongside idiot-check in dennis's config.yaml:
```yaml
plugins:
  enabled:
    - idiot-check
    - localiser
```

Both plugins are active out of the box in all install paths.

### Test pattern for Hermes plugins

Tests live in the Hermes agent repo at `tests/plugins/test_idiot_check.py`.
Use `importlib.util.spec_from_file_location` to load plugin modules without
the relative import issues. Use absolute paths (`Path("/Users/max/...")`)
not `Path.home()` — the sandbox home != real home.

```bash
cd ~/.hermes/hermes-agent
venv/bin/python -m pytest tests/plugins/test_idiot_check.py -v
```

## Scripts

### comcourts-search
Searches Commonwealth Courts Portal for federal court filing records.
Generic utility. No API key required. Returns structured JSON.

### firecrawl-extract
Generic targeted web scraping via Firecrawl API. URL + schema + prompt → JSON.

### ner-id
Named Entity Recognition using Stanza (local, no API). Identifies persons,
orgs, locations. Also has `--check` mode for defamation risk.

### idiot-check
Post-output validation hook (original shell-script version, superseded
by the plugin).

## Adding new practice areas

1. Create `au/skills/<area>_au/skills/<skill>/SKILL.md` (human-facing)
2. Create `au/skills/<area>_au_agent/skills/<skill>/SKILL.md` (agent-facing scanner)
3. Both must include: YAML frontmatter (`name`, `description`), mandatory disclaimer block, AustLII citations where relevant
4. Add to denuto SOUL's skill list
5. `./sync.sh` to deploy

## Pitfalls

- **Understand the landscape before building.** Don't charge ahead with
  search tools or adapters until you've surveyed what's actually accessible.
  Nothing wastes more time than building a fake tool and then having to
  document it can't actually run. The user values proactivity but NOT at
  the expense of getting it right — would rather you ask a question or take
  an extra beat than undo work. When the work scope or target is ambiguous,
  clarify before executing.
- **Profile path in config**: denuto's `external_dirs` points to `~/Code/vibelaw/au/skills/` — if vibelaw moves, update config.yaml
- **Plugin discovery**: user plugins in `~/.hermes/plugins/` need gateway restart to be discovered
- **Plugin tests**: use absolute paths (sandbox home ≠ real home); import via spec, not relative
- **Stanza NER**: first load takes ~10s; models ~200MB in `~/Library/Caches/stanza/`
- **Sync direction**: vibelaw → profile/skillmd (canonical source); never edit the synced copies
- **Citation warnings**: clean outputs with AustLII links should not trigger citation warnings
- **Regionaliser false positives with legal terms**: "practice areas" flagged as "practise verb"; "check defences" flagged as "cheque". Review deterministic CLI output before applying to legal text. See the `localiser` skill pitfalls.
- **AustLII link format**: use `https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/<jurisdiction>/<court>/<year>/<number>.html` for cases, `https://www.austlii.edu.au/au/legis/vic/consol_act/<name>/` for legislation. Never wrap in Google search URLs — the Google-wrapped links in source documents must be cleaned to direct URLs.
- **Context engine hook**: Hermes's ContextEngine ABC (`agent/context_engine.py`) is the right hook for topic-aware compression. The plugin hooks (`pre_llm_call`, `transform_llm_output`) cannot delete messages from the active context — only a custom context engine can reshape the message list at compression time.

## Building reference files from source documents

Pattern for extracting structured legal references from messy source docs:

1. **Scan source docs** for embedded links (ripgrep `http` or `austlii`)
2. **Clean URLs** — remove Google search wrappers (`++[...](https://www.google.com/search?q=...)++`), extract the real AustLII URL
3. **Group by practice area** — personal injury, defamation, contracts, etc.
4. **Write per-area files** with:
   - Direct clean AustLII links (no redirects, no wrappers)
   - Case party name + citation + one-line relevance statement
   - Practical context (litigation strategy, checklist steps)
5. **Wire into SOUL.md** — add a reference table so denuto knows which file to load for which type of question
6. **AU localisation** — run user-facing reference text through Regionaliser CLI (`--region au`), review for false positives (legal terms)

See `references/reference-building-pattern.md` for the full workflow with examples from this session.

## Reference

- VibeLaw repo: `~/Code/vibelaw/`
- Dennis profile: `~/.hermes/profiles/dennis/`
- SkillMD library: `~/Code/skillmd/library/legal_au/`
- US legal package: `~/Code/skillmd/library/legal/` (151 skills, 12 practice areas)
- Gap analysis: `~/Code/vibelaw/docs/US-AU-GAP-ANALYSIS.md`
- Session management plan: `references/session-management-plan.md`
- Reference building pattern: `references/reference-building-pattern.md`
- Denuto voice convention: `references/denuto-voice-convention.md` — naming, quotes, ASCII art

## Context Engine Plugin

A custom Hermes context engine for topic-aware compression is designed but not yet built.
Build prompts live at `~/Code/context-engine-vibelaw/prompts/` (5 parallel lanes).
The engine replaces the default ContextCompressor with one that:
- Detects legal topics via Stanza NER + keyword taxonomy
- Identifies noise (debugging spirals, tool storms)
- Compresses noise to one line, preserves legal reasoning in detail
- Exposes recall tools (vibelaw_recall, vibelaw_search, vibelaw_expand)
- Fires proactively on topic drift, not just token limit

Key insight: Hermes's ContextEngine ABC (`agent/context_engine.py`) is the right hook.
The `compress()` method receives the full message list and returns a new one — full control.
Plugin hooks (`pre_llm_call`, etc.) can only inject/modify, not delete from context.

## Installer

`install.sh` handles all dependencies for a fresh dennis setup (7 steps):
1. Checks Hermes is installed
2. Installs stanza + openai into Hermes venv
3. Downloads Stanza English NLP model
4. Installs Localiser — clones localiser, builds AU DB, installs Hermes plugin
5. Syncs skills to dennis profile
6. Installs idiot-check plugin
7. Writes dennis config.yaml with both plugins enabled

## Docker

```bash
cp .env.example .env                 # add API key
docker compose up -d                 # build (first time ~10 min)
 docker compose run --rm dennis chat  # interactive session
```

`Dockerfile` installs Hermes, VibeLaw, Stanza, Localiser, and both
plugins. Persistent volumes for sessions and config. API key via `.env` file.
`docker-compose.yml` for one-command interactive use.
