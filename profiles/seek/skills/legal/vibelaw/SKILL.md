---
name: vibelaw
description: Build, deploy, and extend the VibeLaw Australian legal skills package — Hermes profiles, two-tier skills, plugins, utilities, gap analysis, and search capabilities against US legal packages. Currently 93 skills across 16 practice areas.
---

# VibeLaw — Australian Legal Skills Package

## What it is

A self-contained git repo at `~/Code/vibelaw/` containing 92 Australian legal
skills across 16 practice areas, a Hermes profile (dennis), plugins, scripts,
and gap analysis against the `anthropics/claude-for-legal` US package (151 skills).

Canonical source of truth. Synced to the denuto Hermes profile and the SkillMD
library via `sync.sh`.

## Package structure

```
~/Code/vibelaw/
├── au/skills/              # 92 SKILL.md files across 16 practice areas
│   ├── infrastructure_au/   # vibelaw-onboard, vibelaw-customize, matter-workspace, abn-validator
│   ├── employment_au/       # worker-classification, hiring-review, termination-review, wage-hour-qa, policy-drafting, internal-investigation, leave-tracker
│   ├── employment_au_agent/ # employment-scan, termination-scan, award-classification-scan
│   ├── commercial_au/       # nda-review, saas-review, vendor-review, contract-review, proposal-review
│   ├── corporate_au/        # board-minutes, written-consent, entity-compliance
│   ├── corporate_au_agent/  # corporate-compliance-scan, director-duties-scan
│   ├── privacy_au/          # privacy-review, dpa-review, pia-generation, dsar-response
│   ├── product_au/          # launch-review, quick-check, marketing-review, feature-risk
│   ├── consumer_au/         # acl-review
│   ├── consumer_au_agent/   # acl-scan
│   ├── strata_au/           # strata-disputes
│   ├── strata_au_agent/     # strata-scan
│   ├── litigation_au/       # matter-intake, matter-briefing, demand
│   ├── litigation_au_agent/ # litigation-risk-scan, privilege-scan
│   ├── ip_au/               # tm-clearance, ip-clause, ip-infringement, ip-demand
│   ├── ip_au_agent/         # ip-contract-scan
│   ├── regulatory_au/       # regulator-response, submission
│   ├── regulatory_au_agent/ # regulatory-risk-scan
│   ├── ai-governance_au/    # ai-inventory, ai-impact-assessment, vendor-ai-review, ai-policy
│   ├── ai-governance_au_agent/ # ai-compliance-scan
│   ├── publishing_au/       # copyright, defamation, vilification, content protection, ai-legal-writing, copyright-tech
│   ├── publishing_au_agent/ # copyright-scan, defamation-scan, vilification-scan, copyright-tech-scan
│   ├── traffic_au/          # offences, parking, drink-driving, fights
│   ├── traffic_au_agent/    # traffic-scan, parking-scan, drink-driving-scan, fights-scan
│   ├── research_au/         # case-law-search, federal-law-search, legal-search, session-deep-parse
│   ├── law-student_au/      # aglc4-citation, case-brief, priestley-contracts/torts/constitutional
│   └── legal-clinic_au/     # client-letter, self-help-guide, form-helper
├── au/reference/           # Structured legal reference library (13 files, split by practice area)
│   ├── README.md                         # Index + usage notes
│   ├── AUSTRALIAN_LEGAL_REFERENCE.md     # System overview, regulators, vernacular
│   ├── BUSINESS_COMMERCIAL.md            # Corps Act, ACL, contracts, unconscionable conduct
│   ├── CONSUMER_LAW.md                  # ACL — consumer guarantees, s18, remedies, ACCC
│   ├── STRATA_TITLE.md                  # State strata legislation, OC duties, by-laws, NCAT/VCAT
│   ├── VCAT_STRATA.md                   # Victorian strata litigation — precedents, 5-tier system
│   ├── INTERNET_DIGITAL_PRIVACY.md       # Privacy Act, spam, online safety, defamation
│   ├── INTELLECTUAL_PROPERTY.md          # Copyright (fair dealing), TM, patents, designs
│   ├── EMPLOYMENT_WORKPLACE.md           # Fair Work, unfair dismissal, WHS, superannuation
│   ├── LITIGATION_DISPUTES.md            # Court hierarchy, costs, LPP, discovery, Calderbank, appeals
│   ├── PERSONAL_INJURY_NEGLIGENCE.md     # Council liability, footpath/pothole, public authority
│   ├── AUSTRALIAN_CASE_CITATIONS.md      # 26 foundational HCA cases across 5 vectors
│   ├── COURT_HIERARCHY.md                # Federal + state courts, citation format, abbreviations
│   └── LEGAL_RESEARCH_GUIDE.md           # Research methodology, sources, LawCite, search tips
├── au/SOUL.md              # dennis profile personality (references the library)
├── dennis/                 # Concept doc — what dennis is, services, capabilities
│   └── README.md
├── scripts/                # comcourts-search, firecrawl-extract, legal-search, ner-id, ner-digest, sentiment-id, dep-id, coref-id, deep-digest, session-close-hook, check-updates
├── docs/                   # US-AU-GAP-ANALYSIS.md, expansion-prompts.md, prompt-au-english-skill.md
├── .hermes/plans/          # Implementation plans
│   ├── 2026-05-20_131500-self-contained-session-mgmt.md  # Phase 1+2 session management
│   └── 2026-05-20_134500-context-engine-parallel-build.md # Context engine 5-lane build
├── sync.sh                 # rsync to denuto profile + skillmd library
├── install.sh              # One-click dependency installer (stanza, openai, plugins, profile)
├── Dockerfile              # Container build with full Hermes + VibeLaw + Stanza + Localiser
├── docker-compose.yml      # One-command Docker interactive use
├── .env.example            # API key template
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
Model: deepseek-chat (configurable). Config template at `templates/config.yaml`.

**Profile design principles:**
- **Legal-only toolsets** — terminal, file, web, search, skills, memory, session_search,
  delegation, clarify, todo, code_execution. No spotify, homeassistant, discord tools.
  Messaging platforms (Telegram, WhatsApp, Discord) still work through the gateway —
  those are separate from agent toolsets.
- **Custom Dennis skin** — austere solicitor's office theme (browns, golds, photocopier
  vibes). Thinking verbs from the film. Set as default via `display.skin: dennis`.
- **Two plugins** — idiot-check (output validation) + localiser (AU English). Both active
  out of the box in all install paths.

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
not `Path.home()` — the sandbox home ≠ real home.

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
Cross-domain: works on any text, not just legal. Used successfully on
Claude Code command history, technical documentation, session transcripts.

### ner-digest
NER-enriched session telemetry. Expects events with a `user_messages` key
(or `user_messages` in the digest dict). Only processes the first 10K chars
per call. For files with different key names (e.g., `display` in Claude
command-history), use `ner-id --file` instead.

### idiot-check
Post-output validation hook (original shell-script version, superseded
by the plugin).

### check-updates
GitHub update checker. Runs `git fetch` against the configured remote,
reports whether local is behind. `--pull` flag auto-updates via `git pull --ff-only`.
Exit codes: 0=current, 1=behind, 2=no remote configured.
Integrated into `sync.sh` as `--check-updates` (check only) and `--pull`
(check + pull + sync). Wired into `au/SOUL.md` as a startup instruction so
dennis always works from the latest skills.

### abn-lookup
ABN lookup via ABR public website (HTML scraping — no API key needed).
Queries `abr.business.gov.au/SearchByAbn.aspx`, parses entity name,
status, type, GST registration, and location. Supports ABN detail lookup
and business name search. Used by the `abn-validator` skill. JSON mode
available. Rate limit: ~1 req/sec (government service).

## Adding new practice areas

1. Create `au/reference/<AREA_REFERENCE>.md` — structured reference with legislation, cases, AustLII links, practical points
2. Create `au/skills/<area>_au/skills/<skill>/SKILL.md` (human-facing)
3. Create `au/skills/<area>_au_agent/skills/<skill>/SKILL.md` (agent-facing scanner)
4. Both skills must include: YAML frontmatter (`name`, `description`), mandatory disclaimer block, AustLII citations where relevant
5. Add to `au/SOUL.md`: update skill count, add skills to practice area list, add reference file to reference table
6. **Count-update burden** — after any skill/reference count change, update ALL of these. The fastest method is a targeted sed sweep, then verify:
   ```bash
   cd ~/Code/vibelaw
   for f in dennis/README.md Dockerfile docs/GAP_PLAN.md docs/US-AU-GAP-ANALYSIS.md \
            README.md install.sh; do
     sed -i '' 's/OLD skills/NEW skills/g; s/OLD SKILL/NEW SKILL/g; \
                s/OLD practice areas/NEW practice areas/g' "$f"
   done
   # Then patch the skill manifests separately (vibelaw + australian-legal SKILL.md)
   ```
   Full file list: `au/SOUL.md`, `install.sh`, `Dockerfile`, `README.md`,
   `dennis/README.md`, `docs/US-AU-GAP-ANALYSIS.md`, `docs/GAP_PLAN.md`,
   `au/reference/README.md` (copy to `au/skills/README.md` after editing),
   `~/.hermes/profiles/seek/skills/legal/vibelaw/SKILL.md` (description),
   `~/.hermes/profiles/seek/skills/legal/australian-legal/SKILL.md` (heading + tables).
7. Run `./sync.sh` to deploy

### Building skills at scale with subagent delegation

When building many skills at once (10+ per session), use `delegate_task` to
parallelise the work across subagents. Validated pattern from 2026-05-22
build session (12 practice-area skills built in parallel batches):

1. **Build one skill yourself first** — the most complex or foundational one
   in the practice area. This sets the pattern and validates conventions for
   the subagents.
2. **Delegate in batches of 3-5 skills per subagent** — more than 5 risks
   timeout at 600s. Each subagent needs in its context:
   - Full Vibelaw conventions (YAML frontmatter, section structure, disclaimer
     block, reference paths, output format, naming, AU spelling)
   - The practice area's reference file path
   - Key legislation and HCA/AustLII cases to cite
   - The exact target directory paths
3. **Batch by practice area** — one subagent gets all employment, another
   all corporate. Don't mix practice areas in one subagent.
4. **Expect ~500-600s per batch of 5 skills.** Subagents that complete fewer
   API calls may time out before writing all files. Check what was written:
   `find au/skills/<area> -name "SKILL.md" -newer <timestamp-ref-file>`.
   Rebuild any missing files yourself.
5. **Post-delegation cleanup** — verify file sizes (each should be 8-15KB),
   check frontmatter format, run the count-update sed sweep, sync.

## Pitfalls

- **Understand the landscape before building.** Don't charge ahead with
  search tools or adapters until you've surveyed what's actually accessible.
  Nothing wastes more time than building a fake tool and then having to
  document it can't actually run. The user values proactivity but NOT at
  the expense of getting it right — would rather you ask a question or take
  an extra beat than undo work. When the work scope or target is ambiguous,
  clarify before executing.
- **Profile path in config**: dennis's `external_dirs` points to `~/Code/vibelaw/au/skills/` — if vibelaw moves, update config.yaml
- **Plugin discovery**: user plugins in `~/.hermes/plugins/` need gateway restart to be discovered
- **Plugin tests**: use absolute paths (sandbox home ≠ real home); import via spec, not relative
- **Stanza NER**: first load takes ~10s; models ~200MB in `~/Library/Caches/stanza/`
- **Sync direction**: vibelaw → profile/skillmd (canonical source); never edit the synced copies
- **Citation warnings**: clean outputs with AustLII links should not trigger citation warnings
- **Regionaliser false positives with legal terms**: "practice areas" flagged as "practise verb"; "check defences" flagged as "cheque". Review deterministic CLI output before applying to legal text. See the `localiser` skill pitfalls.
- **AustLII link format**: use `https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/<jurisdiction>/<court>/<year>/<number>.html` for cases, `https://www.austlii.edu.au/au/legis/vic/consol_act/<name>/` for legislation. Never wrap in Google search URLs — the Google-wrapped links in source documents must be cleaned to direct URLs.
- **Massive skill-building workflow**: when building large batches of skills (10+), use `delegate_task` with up to 3 parallel subagents. Each subagent needs: full YAML conventions, reference file paths, directory naming pattern, word count targets, and Australian-specific legal context. Subagents on deepseek-v4-pro may time out at 600s — always check partial writes with `find ... -name "SKILL.md"` and fill gaps manually. The agent that built the plan should also build the first skill in each practice area to set the pattern before delegating.
- **Count-update sed batch**: after every batch of new skills, update counts across ALL of these files in one pass. Use `sed -i ''` to batch-replace old count → new count: `au/SOUL.md`, `README.md`, `dennis/README.md`, `install.sh`, `Dockerfile`, `docs/GAP_PLAN.md`, `docs/US-AU-GAP-ANALYSIS.md`, `~/.hermes/profiles/seek/skills/legal/vibelaw/SKILL.md` (description), `~/.hermes/profiles/seek/skills/legal/australian-legal/SKILL.md` (heading + tables). Then `cp au/reference/README.md au/skills/README.md` to sync the two identical READMEs. Then `./sync.sh`. Never update one file at a time — the user catches the mismatches.
- **Subagent context density**: subagents need dense context to succeed. Include: exact frontmatter format, mandatory disclaimer wording, reference file paths, directory naming convention (`<name>-au` with -au suffix), output format expectations, word count targets, and AU-specific legislation/cases to cite. Vague instructions produce vague skills. Specific instructions with statutory sections and case names produce quality skills.
- **AustLII Cloudflare blocking**: AustLII uses Cloudflare bot protection — `curl` and `firecrawl_scrape` get JS challenge pages, not case content. When verifying practitioner-contributed case citations, expect this block. Workarounds: use browser tools (`browser_navigate`) if available, or search via Google for law firm articles discussing the case. Note verification gaps in reference files so future readers know which cases need manual confirmation.
- **Context engine hook**: Hermes's ContextEngine ABC (`agent/context_engine.py`) is the right hook for topic-aware compression. The plugin hooks (`pre_llm_call`, `transform_llm_output`) cannot delete messages from the active context — only a custom context engine can reshape the message list at compression time.
- **Over-correction chains with config templates**: when changing a value that appears in multiple files (model name, repo URL, profile name), grep ALL templates and configs FIRST, then change them ALL in one pass. Never fix one file, discover another needs fixing, then find a third — it wastes turns and makes the user do the error-checking. Pattern: `grep -rn "old-value" install.sh Dockerfile sync.sh au/SOUL.md README.md` → change all → verify all → commit once.
- **Skill naming convention drift**: pre-2026-05-22 skills use directory names
  without `-au` suffix (e.g., `nda-review/`, `privacy-review/`) but frontmatter
  `name` WITH `-au` (e.g., `nda-review-au`). Subagent-built skills from the
  2026-05-22 build session use directory names WITH `-au` (e.g.,
  `hiring-review-au/`). Both patterns work because Hermes resolves by frontmatter
  `name`, not directory. New skills should follow the `-au` suffix convention
  in both directory and frontmatter for consistency. Don't rename existing
  skills — it breaks sync.
- **Skill counting**: count SKILL.md files with `find au/skills -name "SKILL.md" | wc -l`,
  NOT directory counts. Some practice area directories exist as placeholders
  (e.g., `content-protection-scan/`, `car-accidents/`, `writing_au/`) with
  no SKILL.md inside. Directory count ≠ skill count. Always verify the actual
  file count before updating all manifests.
- **Subagent delegation timeouts**: when delegating 5 skills per subagent with
  deepseek-v4-pro, expect ~500-600s runtime. Subagents that spend time on
  research calls (Firecrawl searches, file reads) before writing may time out
  at 600s before all skills are written. Mitigation: (1) batch 3-4 skills max
  per subagent, (2) pre-load reference files into the context so subagents
  don't need to search for them, (3) after timeout, check what was written
  with `find au/skills/<area> -name "SKILL.md"` and rebuild missing files
  yourself. In the 2026-05-22 session, ~30% of subagent batches timed out but
  70-80% of files were written successfully.
- **ABR/gov website scraping for data skills**: Australian government registries
  (ABR, ASIC, courts) vary in scrapeability. See `references/gov-register-scraping.md`
  for the full pattern: what works (ABR HTML parsing), what doesn't (ASIC JSF + reCAPTCHA),
  and what's paywalled (ASIC director/officeholder data). The ABN lookup script at
  `scripts/abn-lookup.py` implements the working pattern. Key rule: when a government
  site has Cloudflare JS challenge or a JSF/React shell, don't waste turns on curl —
  acknowledge the limitation and move on. The user already expects gov sites to block
  curl.
- **Build-alongside, never overwrite**: when the user provides overlapping
  jurisdiction-specific content, build it ALONGSIDE existing material — don't
  delete, don't replace, don't merge until the user says to. The directive is:
  create both files/directories, fill them both, and reconcile later. This
  produced the `VCAT_STRATA.md` alongside `STRATA_TITLE.md` pattern, and
  the `PLAN.md` alongside `SKILL.md` pattern. The cleaning pass comes after
  the building pass.
- **README duplication**: `au/reference/README.md` and `au/skills/README.md` are identical files maintained in two locations — both must be updated when adding practice areas, skills, or reference files. Easiest approach: edit one then `cp` it over the other, or apply identical patches to both. They diverge silently otherwise (no sync mechanism between them).
- **sync.sh `--delete` destroys overlapping targets**: Both `skills/` and `reference/` used to sync into the SAME target directory (`$SKILLMD_LIB`). The second rsync with `--delete` silently wiped the skills written by the first sync. Fix: sync to separate subdirectories (`$SKILLMD_LIB/skills/` and `$SKILLMD_LIB/reference/`). Run `./sync.sh --verify` after every sync to assert SkillMD + Dennis targets match the source count. The invariant check is integrated into `sync.sh` — it runs automatically after `all` and `--pull` modes, and can be called standalone with `--verify`.
- **Hermes plugin hooks can't run `__init__.py` directly**: Plugins using relative imports (`from .checks import ...`) fail with `ImportError` when run as `python3 __init__.py`. The fix is a standalone wrapper script that adds the plugins dir to `sys.path` and imports the plugin as a package. See `scripts/idiot-check-hook.py` for the pattern: `sys.path.insert(0, expanduser("~/.hermes/plugins")); from idiot_check.checks import run_transform_checks`. The wrapper reads Hermes hook JSON from stdin, runs the check, and writes transformed JSON to stdout. Configure the hook in `config.yaml` as `command: python3 <repo>/scripts/idiot-check-hook.py`.
- **Project QA health check**: Dennis had several operational issues that weren't visible from skill counts alone. The pattern for a health check: (1) Run `./sync.sh --verify` to check SkillMD and Dennis target counts match source, (2) Check config.yaml has plugins.enabled as a YAML list not a JSON string, (3) Test the hook command with `echo '{"output":"test"}' | python3 scripts/idiot-check-hook.py` — must exit 0, (4) Run `find ~/.hermes/profiles/dennis/skills/legal_au/reference -type f | wc -l` to confirm reference files are packaged, (5) Check `grep 'plugins.enabled' config.yaml` shows a proper list. Fix issues before relying on Dennis for live work.
- **Profile name**: use `dennis` (lowercase) for all Hermes profile references. The film
  character is "Dennis Denuto" (preserved unchanged in quotes/attributions —
  never bulk-rename the character name). Messaging is "More Lawrence than Dennis."
  When the user renames the profile, do targeted replacements — do NOT run a blanket
  sed on the entire repo or you'll turn "Dennis Denuto" into "Dennis Dennis."
- **AustLII case verification when blocked**: AustLII uses Cloudflare bot protection —
  `curl` and `firecrawl_scrape` will get a JS challenge page, not the case content.
  When verifying practitioner-contributed case citations:
  1. Try `browser_navigate` (requires Camofox browser running) as primary workaround
  2. If unavailable, try Google cache or Jade.io as secondary sources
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

## Handling user-contributed domain expertise

When the user provides detailed legal/domain content (precedent summaries, procedural
frameworks, case citations with reasoning), the workflow is:

1. **Validate** — attempt to verify case citations on AustLII. If blocked (Cloudflare),
   try browser tools, then Jade.io, then Google cache. See AustLII verification pitfall
   above for when to proceed without full verification.
2. **Structure** — don't just dump the content. Identify the organising principle:
   causes of action, statutory framework, chronological precedents, procedural checklist.
   The user's raw material typically has implicit structure — make it explicit with
   headings, tables, and cross-references.
3. **Integrate** — plug into the existing library. Does it expand an existing reference
   file, or warrant a dedicated one? Does it need new skills, or just reference material?
   The decision rule (see dedicated-reference pitfall above) is: 5+ precedents + own
   procedural framework = dedicated file. Otherwise, expand the general reference.
4. **Cross-reference** — update the general reference to point to the dedicated file,
   update skill reference sections to include the new file, update SOUL.md's reference
   table. The material should be reachable from every entry point a future dennis
   instance might take.
5. **Disclaim the verification gap** — if cases couldn't be verified on AustLII, add a
   banner at the top of the reference file stating which cases need manual confirmation.
   Don't hide the uncertainty.

## Gap filling with PLAN.md

When doing a systematic gap analysis against the US `claude-for-legal` package:

1. Create a master `docs/GAP_PLAN.md` summarising all practice areas, their US skill
   counts, current AU coverage, and priority order.
2. For each gap area, create `au/skills/<area>_au/skills/PLAN.md` containing:
   - Australian context (legislation differences, regulator swaps, terminology changes)
   - Key HCA/AustLII cases
   - The full skill list with US→AU mappings, priorities (★★★/★★/★), and adaptation notes
   - Build order (which skills to build first and why)
   - Agent scanner requirements
   - Reference file requirements
3. For partially-covered areas (1 skill but 5+ needed), also create a PLAN.md listing
   the expansion needed. Don't treat them as "done" just because they have one skill.
4. The PLAN.md serves as a self-contained brief — a future agent (or human) should be
   able to read it, understand the domain, and start building skills without additional
   research.
5. PLAN.md files live in `au/skills/<area>_au/skills/PLAN.md` (alongside the future
   skill directories), not in `docs/`. They're closer to where the work happens.

## Dennis Skin

A custom Hermes CLI skin at `skins/dennis.yaml` — austere solicitor's office
aesthetic. Browns, muted golds, warm tones. No flash, no neon.

Key design choices:
- **Colors** — banner_border `#8B7355` (old desk), banner_title `#DAA520` (brass
  nameplate), banner_text `#F5DEB3` (aged paper). Dark brown status bar.
- **Spinner faces** — 😰 (I'm shitting myself), 📋 (checking the files), 🖨️
  (photocopier's broken), ☕ (cuppa), ⚖️ (weighing it up)
- **Thinking verbs** — "finding the vibe", "checking Mabo", "consulting the
  constitution", "breaking the photocopier", "shitting myself", "resting my case"
- **Wings** — ⚖️, 📋, 🖨️, and quote marks
- **Branding** — agent_name "Dennis", welcome "It's the vibe of the thing.",
  goodbye "I rest my case. ☕"
- **Tool emojis** — terminal → 🖨️, web_search → 🔍, file → 📋

Set as default via `display.skin: dennis` in config.yaml. The skin file lives at
`~/.hermes/skins/dennis.yaml` and in the repo at `skins/dennis.yaml`. Dockerfile
copies it to `/root/.hermes/skins/`.

Full reference: `templates/dennis-skin.yaml` — copy and modify for new profiles.

## Custom Personality

Dennis includes a named custom personality in `agent.personalities`:

```yaml
agent:
  personalities:
    dennis: >
      You are Dennis — the Australian legal assistant. You carry the name of
      Dennis Denuto from The Castle, but you're built to be more Lawrence
      Hammill QC: the retired barrister who shows up pro bono when it counts.
      ...
      You work from the vibe of the thing — and you get it right.
```

This injects Dennis's persona as a system-level personality that can be selected
via `/personality dennis`. The full personality text lives in the config templates
(install.sh and Dockerfile) and in the Dennis profile's config.yaml.

The SOUL.md provides the same persona for non-CLI contexts (gateway, Docker).

## Reference

- VibeLaw repo: `~/Code/vibelaw/`
- Dennis profile: `~/.hermes/profiles/dennis/`
- SkillMD library: `~/Code/skillmd/library/legal_au/`
- US legal package: `~/Code/skillmd/library/legal/` (151 skills, 12 practice areas)
- Gap analysis: `~/Code/vibelaw/docs/US-AU-GAP-ANALYSIS.md`
- Gap filling master plan: `~/Code/vibelaw/docs/GAP_PLAN.md` — priority order, per-area PLAN.md pointers
- Session management plan: `references/session-management-plan.md`
- Reference building pattern: `references/reference-building-pattern.md`
- Dennis voice convention: `references/dennis-voice-convention.md` — naming, quotes, ASCII art
- Plugin location convention: `references/plugin-location-convention.md` — law in vibelaw, general in skillmd
- Job-split-n-soop tiers: `references/job-split-n-soop-tiers.md` — full model mapping per tier
- Profile config template: `templates/config.yaml` — canonical dennis config.yaml (legal-only, no display bloat)
- Skin template: `templates/dennis-skin.yaml` — full Hermes YAML skin for copying and modifying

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

## Profile Distribution (Separate Repo)

The Dennis profile is packaged as a **Hermes profile distribution** — a separate
git repo that anyone can install with one command:

```bash
hermes profile install github.com/z9t/dennis
```

Distribution structure:
```
dennis-profile/
├── distribution.yaml     # name, version, env-var requirements
├── SOUL.md               # Dennis personality (from vibelaw/au/SOUL.md)
├── config.yaml           # model (GPT-5.5), agents, toolsets, plugins, display
├── skills/legal_au/      # all 92 legal skills (bundled, no external deps)
├── skins/dennis.yaml     # austere solicitor's office skin
├── .env.EXAMPLE          # API key template (copied to .env by user)
├── .gitignore            # excludes .env only
└── README.md             # install/use instructions
```

The VibeLaw README links to this repo as the recommended install path.
Updates: `hermes profile update dennis` — pulls new commits, preserves memories and sessions.

**When to update the distribution:** after any change to SOUL.md, config.yaml,
skin, or skills in vibelaw. Sync skills from vibelaw with `sync.sh --dennis`,
then copy SOUL + config + skin into the dennis-profile repo, commit, push.

**Distribution config** uses `openai/gpt-5.5` as default model, `display.skin: dennis`,
and three plugins: `idiot-check`, `localiser`, `job-split-n-soop`.

## job-split-n-soop Plugin

A general-purpose agent orchestration plugin. Canonical home at
`~/Code/skillmd/plugins/job-split-n-soop/` (NOT vibelaw — it's infrastructure,
not legal). See `references/plugin-location-convention.md` for the rule.

Provides the tool `job_split_n_soop(task, tier)`: 
- Discovers available worker profiles
- Decomposes a complex task into sub-tasks using LLM (GPT-5.5)
- Assigns each sub-task to the right worker profile
- Returns Kanban-ready cards: implementation + QA-Eval gate + SOOP oversight
- The calling agent then creates Kanban cards with `kanban_create()`

**Four model tiers** (controls which model each worker profile uses):
- `h` (high) — all GPT-5.5
- `m` (mixed) — GPT for builders/architects, DeepSeek for research, MiniMax for support
- `l` (low) — all cheapest (MiniMax M2.7, DeepSeek chat)
- `f` (free) — OpenRouter free models + local

**Architecture:**
- `plugin.yaml` — manifest with `provides_hooks: [pre_llm_call]`
- `__init__.py` — `register(ctx)` calls `ctx.register_tool()` with OpenAPI schema + handler
- Decomposer: calls GPT-5.5 with structured prompt, returns JSON array of {title, assignee, body}
- Profile discovery: `subprocess.run(["hermes", "profile", "list"])`, filters system profiles
- Model mapping: TIER_MODELS dict maps profile → model per tier

**QA-Eval gates:** for each implementation card, a QA card is created assigned to `qa-eval`.
When implementation completes, QA runs → either passes (completes) or blocks with feedback.
SOOP card monitors overall progress.

**Pitfalls:**
- Plugin discovery needs gateway restart after first install
- The `hermes plugins list` command may not show user plugins in the same table as bundled
- QA-Eval profile MUST exist on the system (`hermes profile create qa-eval`)
- SOOP profile MUST exist and the gateway dispatcher must be running
- Profile names in decomposition must match actual profile names (dispatcher silently drops unknowns)

## Installer

`install.sh` handles all dependencies for a fresh dennis setup (7 steps):
1. Checks Hermes is installed
2. Installs stanza + openai into Hermes venv
3. Downloads Stanza English NLP model
4. Installs Localiser — clones localiser, builds AU DB, installs Hermes plugin
5. Syncs skills to dennis profile
6. Installs idiot-check plugin
7. Writes dennis config.yaml with plugins enabled and legal-only toolsets

Also copies `job-split-n-soop` plugin from `vibelaw/plugins/` into `~/.hermes/plugins/`.

## Docker

```bash
cp .env.example .env                 # add API key
docker compose up -d                 # build (first time ~10 min)
docker compose run --rm dennis chat  # interactive session
```

`Dockerfile` installs Hermes, VibeLaw, Stanza, Localiser, and both
plugins. Persistent volumes for sessions and config. API key via `.env` file.
`docker-compose.yml` for one-command interactive use.
