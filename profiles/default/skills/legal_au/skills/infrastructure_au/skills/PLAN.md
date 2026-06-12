# Cross-Cutting Infrastructure — Build Plan

These are not practice-area skills — they're the "operating system" of a legal AI.
The US package ships all three in every plugin. We need one Australian version of each.

**Priority:** ★★★ — these unlock every practice area

---

## 1. vibelaw-customize-au

**US equivalent:** `customize` (13 copies across all plugins)

**What it does:** Adapts the legal AI to a specific organisation. Sets jurisdiction,
company name, industry, risk tolerance, preferred language, output formats.
The agent reads this config before doing any domain work.

**AU-specific config:**
- Jurisdiction: NSW, Victoria, Queensland, WA, SA, Tasmania, ACT, NT, or Commonwealth
- Entity type: Individual, sole trader, partnership, Pty Ltd, public company, trust, government
- ABN/ACN (auto-validated)
- GST registration status
- Industry: ACCC/ASIC industry classification
- Risk tolerance: conservative / balanced / aggressive
- Preferred language: plain English / formal legal / hybrid
- Output format preferences
- Existing legal relationships (solicitors, barristers, in-house counsel)

**Output:** Writes a config file to `~/.hermes/profiles/dennis/settings/` or a
Hermes workspace that all practice-area skills read before operating.

**Build:** Single skill file. ~300-500 lines. Configuration wizard format.

---

## 2. vibelaw-onboard-au

**US equivalent:** `cold-start-interview` (13 copies)

**What it does:** First-use interview. Asks structured questions to understand the user's
context. Builds a profile that `customize` uses.

**AU-specific questions:**
1. Are you an individual, business, or organisation?
2. Which state/territory are you in? (determines state legislation, tribunal)
3. What industry are you in?
4. Do you have existing legal representation? Solicitor? Barrister? In-house?
5. What's your risk tolerance? (conservative — brief solicitor for everything; balanced — AI assists but solicitor reviews; aggressive — AI as primary tool)
6. What are the top 3 legal issues you anticipate needing help with?
7. Do you need help with personal matters, business matters, or both?
8. Are there regulatory requirements specific to your industry? (financial services, health, education, construction, etc.)

**Output:** Populates the `customize` config. Directs the user to the relevant practice
area skills based on their answers.

**Build:** Single skill file. ~500-700 lines. Conversational format with branching.

---

## 3. matter-workspace-au

**US equivalent:** `matter-workspace` (10 copies)

**What it does:** Creates a structured workspace for a legal matter — timeline,
documents, parties, deadlines, notes, next steps. The agent reads/writes this
workspace across sessions.

**AU-specific fields:**
- Matter name and reference number
- Client details (ABN/ACN if applicable)
- Other parties (with ABN/ACN where known)
- Court/file numbers (FCA, Supreme, District, Magistrates, NCAT, VCAT)
- Solicitor(s) and barrister(s) on record
- Key dates: filing date, service date, limitation expiry, next directions hearing, trial date
- Limitation period (auto-calculated based on cause of action and state)
- Costs exposure estimate (loser pays — update as matter progresses)
- Calderbank offers made/received
- Evidence log: documents, witness statements, expert reports
- Correspondence log: letters, emails, phone calls
- Discovery/disclosure status
- Next steps with deadlines
- Settlement negotiation position

**Output:** Structured Markdown file in a project folder. Machine-readable for the
agent to reference across sessions. Human-readable for the solicitor to review.

**Build:** Single skill file. ~400-600 lines. Template + population logic.

---

## Build Order

1. `vibelaw-onboard-au` — run first, feeds into customize
2. `vibelaw-customize-au` — reads onboard output, writes config
3. `matter-workspace-au` — used per-matter after initial setup

All three should exist before any Tier 2 practice area is built, because every
practice area skill should read the customize config and work within the
matter-workspace structure.

## Dependencies

These skills have no legal reference dependencies — they're pure infrastructure.
They do need:
- Hermes file system access (to write/read config and workspace files)
- A config file format (YAML, TOML, or JSON)
- Workspace template files (Markdown with YAML frontmatter)

## Directory Location

These will be skills in their own right. Proposed location:
`au/skills/infrastructure_au/skills/<skill-name>/SKILL.md`

They sit alongside practice areas in the skills library and are loaded by
dennis based on context (onboard on first run, customize when config is
missing, matter-workspace when a new matter is opened).
