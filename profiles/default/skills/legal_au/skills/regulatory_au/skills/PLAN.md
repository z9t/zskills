# Regulatory Investigations & Compliance — Gap Filling Plan

**US source:** `regulatory-legal` (9 skills)
**AU directory:** `au/skills/regulatory_au/` (exists, empty)
**AU agent directory:** `au/skills/regulatory_au_agent/` (created)
**Reference:** `au/reference/REGULATORY_INVESTIGATIONS.md` (needs creation)
**Priority:** ★ — niche but essential for in-house counsel

## Australian Context

Australia has a multi-regulator landscape. Unlike the US, there is no single
"AG" or "DOJ" — power is split across specialist federal and state regulators:

| Regulator | Jurisdiction | Key Powers |
|---|---|---|
| **ACCC** | Competition, consumer protection | Compulsory s155 notices, infringement notices, court proceedings, merger clearance |
| **ASIC** | Corporations, financial services | Compulsory examination (s19), banning orders, civil penalties, criminal prosecution |
| **OAIC** | Privacy, FOI, information policy | Determinations, enforceable undertakings, civil penalty proceedings |
| **APRA** | Prudential regulation (banks, insurance, super) | Licensing, directions powers, enforceable undertakings, statutory manager |
| **AUSTRAC** | Anti-money laundering, CTF | Civil penalty orders, enforceable undertakings, criminal prosecution |
| **eSafety Commissioner** | Online safety | Takedown notices, civil penalties, industry standards |
| **ACMA** | Communications, media, spam | Enforceable undertakings, civil penalties, licence conditions |
| **State regulators** | Fair Trading, WHS, EPA, gambling, liquor | Varies by state; enforcement via state tribunals |

## Key Legislation

- Competition and Consumer Act 2010 (Cth) — Part IV (competition), Schedule 2 (ACL)
- ASIC Act 2001 (Cth)
- Privacy Act 1988 (Cth) — OAIC enforcement
- Anti-Money Laundering and Counter-Terrorism Financing Act 2006 (Cth)
- Online Safety Act 2021 (Cth)
- Spam Act 2003 (Cth)
- State Fair Trading Acts (each state has one)

## Skills to Build

### Human-Facing Skills

| # | Skill Name | Priority | Notes |
|---|---|---|---|
| 1 | `regulator-response-au` | ★★★ | Responding to compulsory notices (ACCC s155, ASIC s19, OAIC determinations) — privilege claims, scope challenges, timelines |
| 2 | `submission-au` | ★★ | Regulatory submissions — ACCC, ASIC, Treasury consultations, Parliamentary inquiries |
| 3 | `reg-gap-au` | ★★ | Regulatory gap analysis — which regulators apply to this business/conduct? Multi-agency risk mapping |
| 4 | `reg-watch-au` | ★★ | Regulatory change monitoring — ACCC, ASIC, OAIC, APRA, ACMA enforcement priorities and guidance updates |

### Agent-Facing Scanners

| # | Skill Name | Priority | Notes |
|---|---|---|---|
| 5 | `regulatory-risk-scan-au` | ★★ | Business-wide regulatory exposure scan — identify applicable regulators, compliance gaps, enforcement risk |

## Build Order

1. Create `au/reference/REGULATORY_INVESTIGATIONS.md` — regulator powers, compulsory notice types, privilege, responding to regulators
2. Build `regulator-response-au` (highest stakes — getting a compulsory notice wrong has serious consequences)
3. Build `regulatory-risk-scan-au` (preventative — catch issues before the regulator does)
4. Build `reg-gap-au` (mapping tool)
5. Build `submission-au` + `reg-watch-au` (ongoing operations)

## Reference Requirements

- NEW: `au/reference/REGULATORY_INVESTIGATIONS.md` — must cover:
  - All regulators with jurisdiction, key powers, and contact points
  - Compulsory notice types: ACCC s155, ASIC s19 examination, OAIC determinations
  - Legal professional privilege in regulatory context
  - Self-reporting obligations and leniency policies (ACCC immunity, ASIC cooperation)
  - Record-keeping requirements by regulator
  - Penalty regimes (civil pecuniary penalties, infringement notices, criminal)
  - Cross-regulator coordination (how multiple regulators interact)
