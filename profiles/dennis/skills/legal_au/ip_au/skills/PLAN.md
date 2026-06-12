# Intellectual Property — Gap Filling Plan

**US source:** `ip-legal` (12 skills)
**AU directory:** `au/skills/ip_au/` (exists, empty)
**AU agent directory:** `au/skills/ip_au_agent/` (needs creation)
**Reference:** `au/reference/INTELLECTUAL_PROPERTY.md` (already exists)
**Priority:** ★★ — publishing_au partially covers copyright; trade marks and patents uncovered

## Australian Context

Key differences from US IP law:
- **Fair dealing, not fair use** — 5 specific purposes only (research/study, criticism/review, parody/satire, reporting news, legal advice)
- **No work-for-hire doctrine** — contractors own IP unless assigned in writing
- **Moral rights** — non-assignable, perpetual. Right of attribution and against false attribution
- **IP Australia** — single agency for trade marks, patents, designs, plant breeder's rights
- **Innovation patents** — phased out (no new filings since Aug 2021, existing expire by 2029)
- **No US-style DMCA** — takedown regime is ad hoc; eSafety Commissioner has some powers
- **Passing off** — common law action alongside ACL s18. Broader than US
- **Parallel imports** — allowed for trade marked goods (s123 TM Act) but restricted for copyright

## Key Legislation

- Copyright Act 1968 (Cth)
- Trade Marks Act 1995 (Cth)
- Patents Act 1990 (Cth)
- Designs Act 2003 (Cth)
- Plant Breeder's Rights Act 1994 (Cth)
- Circuit Layouts Act 1989 (Cth)

## Skills to Build

### Human-Facing Skills

| # | US Skill | AU Skill Name | Priority | Notes |
|---|---|---|---|---|
| 1 | clearance | `tm-clearance-au` | ★★★ | ATMOSS search via IP Australia — trade mark classes (Nice Classification), distinctiveness test, s44 conflicts, opposition |
| 2 | ip-clause-review | `ip-clause-au` | ★★★ | IP clauses — no work-for-hire, moral rights non-assignable, IP Australia registration, contractor IP assignment |
| 3 | infringement-triage | `ip-infringement-au` | ★★ | IP infringement assessment — copyright, trade marks, patents, designs, passing off, ACL s18 |
| 4 | cease-desist | `ip-demand-au` | ★★ | Letter of demand — TM infringement, passing off, ACL s18 misleading conduct, copyright |
| 5 | invention-intake | `invention-intake-au` | ★ | Patentability assessment — prior art search, innovation patent phase-out, standard patent requirements |
| 6 | fto-triage | `fto-au` | ★ | Freedom to operate — patent landscape search, AU-specific databases |
| 7 | portfolio | `ip-portfolio-au` | ★ | IP asset register — trade mark renewal (10yr), patent annuities, design registrations (5yr) |

### Agent-Facing Scanners

| # | AU Skill Name | Priority | Notes |
|---|---|---|---|
| 8 | `tm-scan-au` | ★★★ | Trade mark search + conflict check — ATMOSS, distinctiveness, s44, deceptively similar marks |
| 9 | `ip-contract-scan-au` | ★★★ | Scan contracts for IP ownership gaps — contractor IP, moral rights waivers, licence scope |

## Build Order

1. Create `au/skills/ip_au_agent/skills/`
2. Build `ip-clause-au` + `ip-contract-scan-au` (highest volume — every commercial contract has IP clauses)
3. Build `tm-clearance-au` + `tm-scan-au` (highest standalone demand — brand protection)
4. Build `ip-demand-au` (pairs with cease-desist letters)
5. Build `ip-infringement-au` (general assessment)
6. Build `invention-intake-au` + `fto-au` (patent-specific, lower volume)
7. Build `ip-portfolio-au` (management tool)

## Reference Requirements

- `INTELLECTUAL_PROPERTY.md` already exists with Copyright Act, TM Act, fair dealing, key cases
- May need expansion for: ATMOSS search process, patent application procedure, design registration, IP Australia fee schedules

## Overlap with Publishing

The existing `publishing_au` skills cover copyright, defamation, vilification, and content
protection from a publisher's perspective. The IP skills above cover trade marks, patents,
designs, and IP commercialisation — complementary, not redundant. Copyright-tech and
copyright-publishing stay in publishing_au; trade marks and patents go to ip_au.
