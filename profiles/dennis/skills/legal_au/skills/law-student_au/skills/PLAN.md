# Law Student — Gap Filling Plan

**US source:** `law-student` (13 skills)
**AU directory:** `au/skills/law-student_au/` (NEW — created)
**Reference:** `au/reference/` (existing references cover most topics)
**Priority:** ☆ low — only if there's a market for AU legal education AI

## Australian Context

AU legal education is fundamentally different from US:
- **Undergraduate** (LLB) or **postgraduate** (JD) — no US-style 3-year JD only
- **Priestley 11** — 11 mandatory subjects for admission (not US 1L curriculum):
  1. Administrative Law
  2. Civil Procedure
  3. Company Law
  4. Contracts
  5. Criminal Law and Procedure
  6. Equity (including Trusts)
  7. Ethics and Professional Responsibility
  8. Evidence
  9. Federal and State Constitutional Law
  10. Property (real and personal)
  11. Torts
- **PLT** — Practical Legal Training after degree, before admission
- **State-based admission** — each state Supreme Court admits. Mutual recognition
- **AGLC4** — Australian Guide to Legal Citation, not Bluebook
- **AustLII** — primary research platform, not Westlaw/Lexis (though they exist)

## Skills to Build

Would need complete rewrite for AU context:

| # | Skill Idea | Notes |
|---|---|---|
| 1 | `priestley-contracts-au` | Contract law for AU students — Australian case law (not US Restatement) |
| 2 | `priestley-torts-au` | Torts — negligence, defamation (AU plaintiff-friendly), nuisance |
| 3 | `priestley-constitutional-au` | Constitutional law — no Bill of Rights, implied freedom, separation of powers (distinct AU model) |
| 4 | `priestley-equity-au` | Equity and trusts — AU Chancery tradition, fiduciary duties |
| 5 | `priestley-evidence-au` | Evidence — Evidence Act 1995, not Federal Rules of Evidence |
| 6 | `aglc4-citation-au` | Citation formatter — AGLC4, not Bluebook |
| 7 | `case-brief-au` | Case briefing tool with AustLII integration |
| 8 | `exam-prep-au` | Exam preparation — IRAC, problem questions, open-book |
| 9 | `mooting-prep-au` | Mooting — submissions, skeleton arguments, court etiquette |
| 10 | `plt-ethics-au` | Professional responsibility — Legal Profession Uniform Law, conduct rules |

## Build Decision

**Not recommended until Tier 1–7 infrastructure is complete.** The existing
reference library and research_au skills already serve law students doing
research. Full curriculum alignment is a separate project requiring:
- Mapping to specific university courses
- Priestley 11 syllabus alignment
- AGLC4 citation formatting (significant engineering)

If the user wants this market, start with `aglc4-citation-au` and `case-brief-au`
as the most generally useful skills that serve both students and practitioners.
