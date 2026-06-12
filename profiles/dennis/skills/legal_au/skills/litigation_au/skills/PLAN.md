# Litigation & Disputes — Gap Filling Plan

**US source:** `litigation-legal` (19 skills)
**AU directory:** `au/skills/litigation_au/` (NEW — created)
**AU agent directory:** `au/skills/litigation_au_agent/` (NEW — created)
**Reference:** `au/reference/LITIGATION_DISPUTES.md` (needs creation)
**Priority:** ★★ High value, moderately complex

## Australian Context

Australian civil litigation differs from the US in fundamental ways that change
risk calculus and strategy:

- **Loser pays costs** — the single biggest difference. Changes whether you sue, defend, or settle
- **No jury trials in civil** — all judge-alone (bench trials). No voir dire, no jury selection
- **No punitive damages** — general rule. Exemplary damages rare and limited
- **No class actions on US model** — representative proceedings under Part IVA FCA Act
- **Discovery** — not "disclosure." Standard discovery is document list + inspection. No depositions
- **Without prejudice privilege** — settlement communications protected
- **Calderbank offers** — formal settlement offers that trigger adverse costs if not beaten
- **Pleadings-based** — statement of claim, defence, reply. Particulars required
- **Split profession** — solicitor instructs barrister for advocacy. Direct access limited
- **Limitation periods** — state-based. Generally 6 years contract, 3 years tort (varies)
- **Federal vs State courts** — FCA, Federal Circuit Court, State Supreme/District/Magistrates
- **VCAT/NCAT** — tribunal jurisdiction for smaller claims, no costs generally

## Key Legislation

- Federal Court of Australia Act 1976 (Cth)
- Federal Court Rules 2011 (Cth)
- Evidence Act 1995 (Cth) — applies in federal courts + ACT
- Uniform Civil Procedure Rules (UCPR) — state-based (NSW: UCPR 2005; VIC: Supreme Court Rules)
- Civil Procedure Act 2010 (Vic) — overarching obligations
- Limitation Acts — state-based
- Corporations Act 2001 — Part IVA representative proceedings (class actions)

## Key HCA Cases

- *Aon Risk Services v ANU* [2009] HCA 27 — case management, late amendment refused
- *Expense Reduction Analysts v Armstrong* [2013] HCA 46 — waiver of privilege
- *Briginshaw v Briginshaw* [1938] HCA 34 — standard of proof in civil matters (Briginshaw principle)
- *Batistatos v RTA (NSW)* [2006] HCA 27 — limitation periods, extension
- *Calderbank v Calderbank* [1975] 3 All ER 333 — Calderbank offers (UK origin, AU adopted)
- *Hazeldene's Chicken Farm v VWA* [2005] VSCA 298 — Calderbank offer principles (Vic)

## Skills to Build

### Human-Facing Skills

| # | US Skill | AU Skill Name | Priority | Notes |
|---|---|---|---|---|
| 1 | matter-intake | `matter-intake-au` | ★★★ | New matter setup — court hierarchy, limitation periods (6yr contract/3yr tort), costs exposure, Calderbank strategy |
| 2 | matter-briefing | `matter-briefing-au` | ★★★ | Brief to counsel — statement of claim, defence, particulars, evidence summary, AGLC4 citations |
| 3 | chronology | `chronology-au` | ★★ | Event chronology — AU date format, court filing dates, service dates, limitation deadlines |
| 4 | claim-chart | `claim-chart-au` | ★★ | Claims and defences matrix — statement of claim, defence, reply, set-off, cross-claim mapping |
| 5 | legal-hold | `legal-hold-au` | ★★ | Document preservation — litigation hold notices, spoliation risk, Privacy Act data retention conflict |
| 6 | privilege-log-review | `privilege-log-au` | ★★ | LPP claims — dominant purpose test (Esso v Commissioner of Taxation), ss118/119 Evidence Act, waiver (Armstrong) |
| 7 | subpoena-triage | `subpoena-triage-au` | ★★ | Subpoena / notice to produce — legitimate forensic purpose test, oppression, privilege, setting aside |
| 8 | demand-draft | `demand-au` | ★★ | Letter of demand, concerns notice (defamation), statutory demands (s459E Corps Act — 21 day deadline) |
| 9 | matter-close | `matter-close-au` | ★ | File closure — costs assessment, appeal deadlines (28 days federal, 21 days NSW), document retention |
| 10 | matter-update | `matter-update-au` | ★ | Matter status updates — interlocutory steps, directions hearings, mediation |

### Agent-Facing Scanners

| # | AU Skill Name | Priority | Notes |
|---|---|---|---|
| 11 | `litigation-risk-scan-au` | ★★★ | Pre-filing risk assessment — costs exposure (loser pays), limitation periods, jurisdiction, prospects, Calderbank strategy |
| 12 | `privilege-scan-au` | ★★ | Identify privileged documents — LPP (dominant purpose), common interest privilege, without prejudice |

## Build Order

1. Create `au/reference/LITIGATION_DISPUTES.md` — court hierarchy, procedure, costs, privilege, limitation periods, key cases
2. Build `matter-intake-au` + `litigation-risk-scan-au` (foundational — unlocks all litigation work)
3. Build `demand-au` (highest volume — letters of demand, statutory demands)
4. Build `matter-briefing-au` (core skill — brief preparation)
5. Build `chronology-au` + `claim-chart-au` (case management pair)
6. Build `legal-hold-au` + `privilege-log-au` + `privilege-scan-au` (evidence management)
7. Build `subpoena-triage-au` (interlocutory disputes)
8. Build `matter-close-au` + `matter-update-au` (ongoing management)

## Reference Requirements

- NEW: `au/reference/LITIGATION_DISPUTES.md` — must cover:
  - Federal + state court hierarchy (HCA, FCA, Federal Circuit, Supreme, District, Magistrates)
  - VCAT/NCAT jurisdiction and limits
  - Costs principles (loser pays, indemnity vs standard, Calderbank)
  - Limitation periods by state and cause of action
  - Legal professional privilege (Evidence Act ss118-119, dominant purpose test)
  - Discovery obligations
  - Representative proceedings (class actions)
  - Appeal rights and time limits
  - Key cases: Aon, Armstrong, Briginshaw, Batistatos, Hazeldene's

## Agent Scanner Mandatory Disclaimer

> This is not legal advice. I am an AI assistant, not a solicitor or barrister.
> This scan identifies potential issues in Australian civil litigation but is not
> a substitute for professional legal advice. Australian litigation carries
> significant costs risk — the loser generally pays the winner's costs, and
> adverse costs orders can exceed the amount in dispute. Brief a litigation
> solicitor before commencing or defending proceedings.
