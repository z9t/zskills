# Corporate / M&A — Gap Filling Plan

**US source:** `corporate-legal` (13 skills)
**AU directory:** `au/skills/corporate_au/` (exists, empty)
**AU agent directory:** `au/skills/corporate_au_agent/` (needs creation)
**Reference:** `au/reference/BUSINESS_COMMERCIAL.md` (already exists, may need M&A expansion)
**Priority:** ★★★ Second-highest after employment

## Australian Context

Australian corporate law is federal — Corporations Act 2001 (Cth). No state
corporate codes, no Delaware. Key differences from US:

- **Corporations Act 2001** — single federal statute, replaces all state corporate law
- **ASIC** — not SEC. Broader remit: companies, financial services, credit, insolvency
- **FIRB** — not CFIUS. Discretionary "national interest" test, not rules-based
- **Pty Ltd vs Public (Ltd)** — proprietary limited is the default (≤50 non-employee shareholders)
- **Director's duties** — ss180–184, civil penalty provisions, ASIC enforcement
- **Insolvent trading** — s588G, personal liability for directors
- **Takeovers** — Chapter 6, 20% mandatory bid threshold
- **PPSR** — Personal Property Securities Register, unified national register
- **Takeovers Panel** — not court-based. Specialist tribunal for takeover disputes
- **ACCC merger clearance** — informal (no mandatory pre-merger notification yet, but changing)

## Key Legislation

- Corporations Act 2001 (Cth)
- ASIC Act 2001 (Cth)
- Foreign Acquisitions and Takeovers Act 1975 (Cth)
- Personal Property Securities Act 2009 (Cth)
- Competition and Consumer Act 2010 (Cth) — Part IV (mergers, ACCC)
- Corporations Regulations 2001

## Key HCA Cases

- *ASIC v Rich* [2009] NSWSC 1229 — director's duty of care (s180)
- *ASIC v Hellicar* [2012] HCA 17 — board minutes as evidence, ASIC v Vines [2007] NSWCA 75
- *Morley v ASIC* [2010] NSWCA 331 — director's duty to disclose
- *Forge v ASIC* [2006] NSWCA 448 — civil penalty jurisdiction

## Skills to Build

### Human-Facing Skills

| # | US Skill | AU Skill Name | Priority | Notes |
|---|---|---|---|---|
| 1 | board-minutes | `board-minutes-au` | ★★★ | Directors' duties (ss180–184), ASIC record-keeping, circulating resolutions, Pty Ltd vs public |
| 2 | written-consent | `written-consent-au` | ★★★ | Circulating resolutions under ss248A/249A, sole director/member company rules |
| 3 | closing-checklist | `closing-checklist-au` | ★★ | M&A completion — ASIC notifications, FIRB conditions, PPSR discharges, share transfers, stamp duty |
| 4 | diligence-issue-extraction | `diligence-au` | ★★ | AU-specific due diligence: PPSR searches, FIRB compliance, native title (NT Act), environmental (state EPAs), stamp duty (state-based) |
| 5 | material-contract-schedule | `material-contract-au` | ★★ | ASX disclosure (if listed), material contract review, s127 execution formalities |
| 6 | entity-compliance | `entity-compliance-au` | ★★ | ASIC annual statements, director ID, beneficial ownership register, PPSR, ATO filings, Modern Slavery reporting |
| 7 | deal-team-summary | `deal-summary-au` | ★ | M&A transaction summary — FIRB, ACCC merger clearance, ASX waivers, Takeovers Panel |
| 8 | integration-management | `integration-au` | ★ | Post-merger integration — employment transfer (Fair Work), IP assignment, lease transfers, state taxes |

### Agent-Facing Scanners

| # | AU Skill Name | Priority | Notes |
|---|---|---|---|
| 9 | `corporate-compliance-scan-au` | ★★ | ASIC, ATO, PPSR compliance check — annual statement due dates, director ID, register maintenance |
| 10 | `director-duties-scan-au` | ★★ | s180–184 risk flags — insolvent trading indicators, conflicts of interest, related party transactions |

## Build Order

1. Create `au/skills/corporate_au_agent/skills/`
2. Build `board-minutes-au` (most commonly requested corporate skill)
3. Build `written-consent-au` (simple, pairs with board-minutes)
4. Build `entity-compliance-au` + `corporate-compliance-scan-au` (year-round utility)
5. Build `director-duties-scan-au` (risk management)
6. Build `diligence-au` (M&A transactions)
7. Build `closing-checklist-au` + `material-contract-au` (transaction completion)
8. Build remaining in priority order

## Reference Requirements

- `BUSINESS_COMMERCIAL.md` covers Corporations Act, director's duties, business structures
- May need expansion for: PPSR search workflow, FIRB application process, ASIC filing requirements, takeovers procedure, ASX listing rules summary

## Agent Scanner Mandatory Disclaimer

> This is not legal advice. I am an AI assistant, not a solicitor or barrister.
> This scan identifies potential issues under the Corporations Act 2001 (Cth) and
> related legislation but is not a substitute for professional legal advice.
> Director's duties breaches carry civil and criminal penalties, and insolvent
> trading exposes directors to personal liability. Brief a corporate solicitor
> before making director decisions or completing a transaction.
