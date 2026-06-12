# Employment & Workplace Law — Gap Filling Plan

**US source:** `employment-legal` (20 skills)
**AU directory:** `au/skills/employment_au/` (exists, empty)
**AU agent directory:** `au/skills/employment_au_agent/` (needs creation)
**Reference:** `au/reference/EMPLOYMENT_WORKPLACE.md` (already exists)
**Priority:** ★★★ HIGHEST — completely unique AU law, highest demand

## Australian Context

Australian workplace law is fundamentally different from the US. Key differences:
- **No at-will employment** — termination requires valid reason (unfair dismissal at 6/12 months)
- **Fair Work Act 2009 (Cth)** — federal system, 10 National Employment Standards (NES)
- **Modern Awards** — industry/occupation-specific minimum standards (121 awards)
- **Enterprise agreements** — collective bargaining above award minimums
- **11.5% superannuation guarantee** (rising to 12% by 2025)
- **General Protections** — adverse action for workplace rights, discrimination
- **Right to disconnect** — new in 2024 for larger employers
- **Fair Work Commission (FWC)** — tribunal, not court. Conciliation before hearing
- **Fair Work Ombudsman (FWO)** — regulator and enforcement

## Key Legislation

- Fair Work Act 2009 (Cth)
- Fair Work Regulations 2009
- Work Health and Safety Act 2011 (Cth) + state WHS Acts
- Superannuation Guarantee (Administration) Act 1992
- Paid Parental Leave Act 2010
- Sex Discrimination Act 1984, Disability Discrimination Act 1992, Age Discrimination Act 2004
- Privacy Act 1988 (employee records exemption for private sector)

## Key HCA Cases

- *Personnel Contracting* [2022] HCA 1 — contractor vs employee: look to the contract, not the "totality"
- *Jamsek* [2022] HCA 2 — same principle, own-business test
- *WorkPac v Rossato* [2021] HCA 23 — casual employment: no firm advance commitment = casual
- *CFMEU v Personnel Contracting* [2022] HCA 1
- *Commonwealth Bank v Barker* [2014] HCA 32 — no implied term of mutual trust and confidence

## Skills to Build

### Human-Facing Skills

| # | US Skill | AU Skill Name | Priority | Notes |
|---|---|---|---|---|
| 1 | hiring-review | `hiring-review-au` | ★★★ | Fair Work Act, Modern Awards, NES, contractor vs employee (Personnel Contracting/Jamsek) |
| 2 | worker-classification | `worker-classification-au` | ★★★ | Employee vs contractor — AU multifactor test superseded by HCA 2022; casual vs permanent (Rossato) |
| 3 | termination-review | `termination-review-au` | ★★★ | Unfair dismissal (6/12 month qualifying), general protections, adverse action, redundancy |
| 4 | policy-drafting | `policy-drafting-au` | ★★ | WHS, EEO, bullying, Modern Award compliance, right to disconnect, psychosocial hazards |
| 5 | handbook-updates | `handbook-updates-au` | ★★ | Annual Award changes, NES updates, super guarantee increases, legislative amendments |
| 6 | wage-hour-qa | `wage-hour-qa-au` | ★★★ | Modern Award classification, penalty rates, overtime, award vs enterprise agreement, underpayment |
| 7 | internal-investigation | `internal-investigation-au` | ★★ | Procedural fairness, WHS psychosocial hazards, protected disclosures (whistleblower), show cause |
| 8 | leave-tracker | `leave-tracker-au` | ★ | NES leave: 4 weeks annual, 10 days personal/carer's, parental, family and domestic violence leave, long service leave (state-based) |

### Agent-Facing Scanners

| # | AU Skill Name | Priority | Notes |
|---|---|---|---|
| 9 | `employment-scan-au` | ★★★ | Review employment contracts for Fair Work compliance, Award coverage, NES minimums |
| 10 | `termination-scan-au` | ★★★ | Pre-termination risk — unfair dismissal exposure, general protections, adverse action, costs |
| 11 | `award-classification-scan-au` | ★★ | Check if a role is correctly classified under a Modern Award |

## Build Order

1. Create `au/skills/employment_au_agent/skills/`
2. Build `worker-classification-au` first (foundational — affects everything else)
3. Build `hiring-review-au` (most commonly requested)
4. Build `termination-review-au` + `termination-scan-au` (highest risk area)
5. Build `wage-hour-qa-au` + `award-classification-scan-au` (most complex, FWO priority)
6. Build `employment-scan-au` (general contract scanner)
7. Build remaining skills in priority order

## Reference Requirements

- `EMPLOYMENT_WORKPLACE.md` already exists at `au/reference/EMPLOYMENT_WORKPLACE.md`
- May need expansion with Modern Award classification tables and specific penalty rate examples
- Add the 4 key HCA cases from 2021-2022 (Personnel Contracting, Jamsek, Rossato, Barker)

## Agent Scanner Mandatory Disclaimer

Every agent-facing skill MUST include:

> This is not legal advice. I am an AI assistant, not a solicitor or barrister.
> This scan identifies potential issues under Australian workplace law but is not
> a substitute for professional legal advice. Employment law is highly fact-specific
> and adverse action/general protections claims can expose employers to uncapped
> compensation. If the matter involves termination, discrimination, or significant
> underpayment, brief an Australian employment solicitor.
