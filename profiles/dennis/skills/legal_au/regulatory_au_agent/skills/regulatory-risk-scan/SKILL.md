---
name: regulatory-risk-scan-au
description: >
  Agent-side business-wide regulatory exposure scan for Australian businesses.
  Maps business activities to the multi-regulator Australian landscape —
  ACCC, ASIC, OAIC, APRA, AUSTRAC, ACMA, eSafety, state Fair Trading, state
  EPA, state WHS — identifies applicable legislation, licence/permit gaps,
  mandatory reporting obligations, recent enforcement actions, and high-risk
  areas (cartel conduct, misleading claims, privacy breaches, AML compliance).
  Produces an exposure matrix. Operational scanner for in-house counsel and
  compliance teams. Use when someone says "regulatory risk check", "what
  regulators apply to us", "compliance gap analysis", "are we exposed",
  "regulatory scan", or "what licences do we need".
argument-hint: "[describe the business — what it does, industry, size, locations/states, customers, data handling, whether regulated entity]"
---

# Regulatory Risk Scan — Business-Wide Exposure (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential regulatory exposure across the
> Australian regulatory landscape based on the information provided. It is
> not a substitute for professional compliance advice. Australian regulators
> have broad enforcement powers and penalties can be severe. Brief a
> regulatory solicitor for a formal compliance review. I cannot be held
> liable for any loss or damage arising from reliance on this scan.

## What This Does

Scans a business for regulatory exposure across the Australian
multi-regulator landscape. Maps business activities to relevant regulators,
identifies applicable legislation, checks licence and permit requirements,
flags mandatory reporting obligations, surfaces recent enforcement actions in
the industry, and identifies high-risk areas. Produces a regulatory exposure
matrix that can be used to prioritise compliance resources.

The human-facing `regulator-response-au` and `submission-au` skills provide
detailed frameworks for responding to specific regulators and making
submissions. This skill scans for exposure before those are needed.

## Scan Protocol

### Step 1: Identify Business Activities

Document what the business actually does. Be specific — the regulatory match
depends on the detail.

- [ ] **Industry sector:** [Financial services / Health / Retail / Technology / Construction / Manufacturing / Energy / Transport / Education / Real estate / Professional services / Hospitality / Agriculture / Mining / Other]
- [ ] **Products or services:** [what is sold or provided]
- [ ] **Customer type:** [Consumers (B2C) / Businesses (B2B) / Government / Mixed]
- [ ] **Revenue:** [<$3M / $3M–$10M / $10M–$50M / $50M–$250M / >$250M]
- [ ] **Employees:** [<15 / 15–100 / 100–500 / 500+]
- [ ] **Locations/States:** [NSW / VIC / QLD / WA / SA / TAS / ACT / NT / national / offshore]
- [ ] **Online presence:** [website, e-commerce, app, social media, email marketing]
- [ ] **Handles personal information?** [Yes/No — if yes, what kinds, how much, offshore?]
- [ ] **Handles payments?** [Yes/No — if yes, payment methods, transaction volumes]
- [ ] **Regulated entity status:** [APRA-regulated / AFSL holder / Credit licensee / AML reporting entity / Listed company / Foreign company registered in Australia / None]
- [ ] **Imports or exports?** [Goods / Services / Both / Neither]

### Step 2: Map to Regulators

Based on the business activities, identify every regulator that has potential
jurisdiction. Use the following regulator-activity mapping.

| Activity | Primary Regulator(s) | Secondary/Overlapping |
|---|---|---|
| Selling goods or services to consumers | **ACCC** (ACL), **State Fair Trading** | ACCC (product safety) |
| Advertising, marketing, claims | **ACCC** (s18 ACL — misleading conduct) | ACMA (spam), Ad Standards (self-reg) |
| Competition, pricing, market conduct | **ACCC** (CCA Part IV — cartels, misuse of market power) | — |
| Financial services, advice, credit | **ASIC** (AFSL, ACL credit licence, Corps Act) | APRA (if deposit-taking or insurance) |
| Company structure, governance | **ASIC** (Corporations Act — directors' duties, financial reporting) | — |
| Collecting/handling personal information | **OAIC** (Privacy Act, APPs, NDB) | eSafety (online safety, children's data) |
| Data breach | **OAIC** (NDB scheme) | ACCC, ASIC, APRA (if their regulated entities) |
| Banking, insurance, superannuation | **APRA** (prudential standards, licensing) | ASIC (conduct), ACCC |
| Handling money, payments, crypto | **AUSTRAC** (AML/CTF — reporting, KYC, IFTIs) | ASIC (if financial product) |
| Email/SMS marketing, telemarketing | **ACMA** (Spam Act, DNC Register) | ACCC (misleading content) |
| Online content, social media | **eSafety Commissioner** (Online Safety Act — cyberbullying, image-based abuse, illegal content) | ACMA |
| Workplace, employment | **Fair Work Ombudsman**, **State WHS regulators** (SafeWork NSW, WorkSafe VIC, etc.) | Fair Work Commission |
| Environmental impact | **State EPA** (NSW EPA, EPA Victoria, etc.) | Commonwealth (EPBC Act — matters of national environmental significance) |
| Building, construction | **State building regulators** (NSW Building Commission, VBA, QBCC) | ACCC (ACL — consumer guarantees) |
| Food, alcohol, pharmaceuticals | **State health/food authorities**, **TGA** (therapeutic goods) | FSANZ |
| Government contracts | **Commonwealth/State procurement bodies** | AusTender |
| Foreign investment | **FIRB** (Foreign Acquisitions and Takeovers Act) | ATO |
| Intellectual property | **IP Australia** (registrations) | ACCC (misleading claims about IP) |

- [ ] List every applicable regulator with a brief note on why they are relevant
- [ ] Flag any regulators the business has not previously considered

### Step 3: Identify Applicable Legislation

For each regulator identified, list the key legislation that applies.

| Regulator | Key Legislation | Relevance to Business |
|---|---|---|
| ACCC | Competition and Consumer Act 2010 (Cth), Schedule 2 (ACL) | [e.g., consumer sales, advertising, standard-form contracts] |
| ASIC | Corporations Act 2001 (Cth), ASIC Act 2001 | [e.g., company obligations, financial services] |
| OAIC | Privacy Act 1988 (Cth), APPs, NDB scheme | [e.g., customer data, staff records, website analytics] |
| APRA | Banking Act 1959, Insurance Act 1973, SIS Act 1993 | [e.g., if regulated entity] |
| AUSTRAC | AML/CTF Act 2006 | [e.g., if reporting entity] |
| ACMA | Spam Act 2003, Do Not Call Register Act 2006 | [e.g., email marketing, telemarketing] |
| eSafety | Online Safety Act 2021 | [e.g., social media, user-generated content, children] |
| Fair Work Ombudsman | Fair Work Act 2009 (Cth) | [e.g., employee entitlements, awards] |
| State Fair Trading | State Fair Trading Act + ACL (as applied law) | [e.g., state-level consumer complaints] |
| State WHS | State WHS Act (harmonised — model WHS laws) | [e.g., workplace safety obligations] |
| State EPA | State environment protection legislation | [e.g., waste, emissions, pollution] |

- [ ] For each piece of legislation, confirm whether the business is in scope
- [ ] Flag legislation the business may not have considered (e.g., Spam Act for email marketing, AML/CTF for businesses handling payments)

### Step 4: Check Licence and Permit Requirements

Many business activities require a licence, permit, or registration. Operating
without one can be a criminal offence.

**Common licence/permit checks:**

- [ ] **AFS licence (ASIC):** required for providing financial services. Check if the business gives financial product advice, deals in financial products, makes a market, operates a registered scheme, provides a custodial or depository service, or provides a crowdfunding service.
- [ ] **Australian credit licence (ASIC):** required for engaging in credit activities. Check if the business provides credit, leases, or credit assistance.
- [ ] **AML/CTF enrolment (AUSTRAC):** required for reporting entities — financial services, bullion dealers, digital currency exchanges, gambling, remittance. Check if the business provides designated services under s6 AML/CTF Act.
- [ ] **APRA licence:** required for deposit-taking institutions, general/life insurers, private health insurers, RSE licensees (superannuation).
- [ ] **State Fair Trading licences:** varies by state — motor vehicle dealers, travel agents, second-hand dealers, pawnbrokers, builders, conveyancers, real estate agents. Check state requirements.
- [ ] **Building/construction licences:** state-based — builder licence, trade contractor licence, owner-builder permit. Queensland has the QBCC. NSW has the Building Commission. Victoria has the VBA.
- [ ] **Liquor licence:** state-based. Required for selling or supplying alcohol. Different categories by venue type.
- [ ] **Food business registration:** state/local council. Required for food preparation and sale. Different requirements for different risk classifications.
- [ ] **Environmental permits:** state EPA. Required for activities that cause emissions, waste discharge, or environmental harm. Also check Commonwealth EPBC Act for matters of national environmental significance.
- [ ] **Workplace/industrial:** no general licence, but check awards and enterprise agreements apply. High-risk work licences for specific activities (forklift, crane, scaffolding).

- [ ] For each applicable licence — do they have it? Is it current? Are conditions being complied with?
- [ ] Flag any licence gaps as 🔴 high priority

### Step 5: Check Mandatory Reporting Obligations

Many regulators require proactive reporting. Failure to report can itself be
a contravention.

**Mandatory reporting checks:**

- [ ] **ASIC — financial reporting:** public companies, large proprietary companies, registered schemes, and disclosing entities must lodge financial reports with ASIC. Check thresholds (2 of 3: >$25M revenue, >$12.5M assets, >50 employees).
- [ ] **ASIC — market disclosure:** listed entities must comply with continuous disclosure obligations under ASX Listing Rules (immediate disclosure of market-sensitive information) and s674 Corporations Act.
- [ ] **ASIC — breach reporting:** AFSL and credit licensees must report significant breaches to ASIC under the reportable situations regime (s912D Corporations Act). Self-report within 30 days.
- [ ] **OAIC — Notifiable Data Breaches (NDB):** APP entities must notify the OAIC and affected individuals of eligible data breaches (likely to result in serious harm) within 30 days of becoming aware.
- [ ] **AUSTRAC — suspicious matter reports (SMRs):** reporting entities must report suspicious matters to AUSTRAC within 24 hours if the suspicion relates to terrorism financing, or within 3 business days for other suspicious matters.
- [ ] **AUSTRAC — threshold transaction reports (TTRs):** reporting entities must report cash transactions of $10,000 or more within 10 business days.
- [ ] **AUSTRAC — international funds transfer instructions (IFTIs):** reporting entities must report IFTIs to AUSTRAC within 10 business days.
- [ ] **ATO — tax reporting:** BAS, IAS, income tax returns, FBT, GST, PAYG withholding, super guarantee. Check lodgement deadlines.
- [ ] **Fair Work Ombudsman:** no general reporting obligation, but wage theft is now criminalised in some states (VIC, QLD). Check compliance with wage obligations.
- [ ] **State WHS — notifiable incidents:** workplace fatalities, serious injuries, and dangerous incidents must be notified to the state WHS regulator immediately.

- [ ] Does the business have systems and processes for each applicable reporting obligation?
- [ ] Flag any reporting gaps as 🔴

### Step 6: Check Recent Enforcement Actions in Industry

What has the regulator been targeting? Recent enforcement actions signal
regulatory priorities and the level of risk in the sector.

**Check these sources:**

- **ACCC media releases and enforcement register:** https://www.accc.gov.au/media/media-releases — search by industry sector and by topic (cartels, consumer, product safety, competition).
- **ASIC media releases and enforcement outcomes:** https://asic.gov.au/about-asic/news-centre/ — search by topic (financial services, credit, governance, insider trading, market manipulation).
- **OAIC determinations and media releases:** https://www.oaic.gov.au/newsroom/ — search for data breach, privacy determinations, CDR.
- **APRA enforcement actions:** https://www.apra.gov.au/news-events-and-publications/media-releases — search for enforceable undertakings, licence conditions, directions.
- **AUSTRAC enforcement actions:** https://www.austrac.gov.au/news-and-media/media-releases — search for civil penalty orders, enforceable undertakings.
- **ACMA enforcement:** https://www.acma.gov.au/media — search for spam, telemarketing, gambling advertising.
- **eSafety enforcement:** https://www.esafety.gov.au/newsroom — search for removal notices, civil penalty proceedings.

- [ ] For each applicable regulator, identify 2–3 recent enforcement actions in the same or similar industry
- [ ] Summarise the conduct, outcome, and penalty
- [ ] Assess whether the business has similar exposure

### Step 7: Flag High-Risk Areas

Identify the areas of highest regulatory risk based on the business profile
and enforcement landscape.

**High-risk categories — Australian regulators' current priorities:**

| Risk Area | Regulator | Indicators of High Risk | Typical Penalties |
|---|---|---|---|
| **Cartel conduct** (price fixing, market sharing, bid rigging) | ACCC | Competitor communications, industry associations, joint pricing decisions | Criminal: 10 years imprisonment. Civil: $50M+ or 30% of turnover |
| **Misleading or deceptive conduct** | ACCC, ASIC | Broad marketing claims, greenwashing, fine print disclaimers, comparison advertising | Civil: $50M+ or 30% of turnover (ACCC). Multiple proceedings common |
| **Privacy and data breaches** | OAIC | Collecting sensitive data, offshore hosting, no DPA with vendors, no breach response plan | Civil penalty: $50M+ or 30% of turnover. OAIC determinations enforceable in court |
| **AML/CTF compliance gaps** | AUSTRAC | High cash transactions, international transfers, no KYC program, no SMR reporting | Civil penalty orders — Westpac $1.3B. CBA $700M |
| **Unfair contract terms** | ACCC, ASIC | Standard-form consumer or small business contracts, unilateral variation clauses, broad indemnities | Terms void. Penalties for proposing/using unfair terms from Nov 2023 |
| **Consumer guarantees non-compliance** | ACCC, State Fair Trading | Refusing refunds for faulty goods, misleading about consumer rights, extended warranty pressure selling | Civil penalties. ACCC and state enforcement |
| **WHS breaches** | State WHS regulators | High-risk industry (construction, manufacturing, transport), no safety system, notifiable incident not reported | Category 1: up to $3M for corporations, 5 years imprisonment for officers (NSW model) |
| **Spam and telemarketing** | ACMA | No consent for commercial messages, no functional unsubscribe, calling numbers on DNC Register | Infringement notices and civil penalties |
| **Continuous disclosure failure** | ASIC | Listed entity, material non-public information not disclosed | Civil penalties. Criminal for dishonest failure |
| **Directors' duties breach** | ASIC | Insolvent trading, failure to act with care and diligence, improper use of position | Civil penalties, disqualification, compensation. Criminal for dishonesty/recklessness |
| **Unlicensed financial services** | ASIC | Providing financial advice without AFSL, unregistered managed investment scheme | Criminal: 5 years imprisonment. Civil penalties |

- [ ] For each high-risk area, assess whether the business has exposure
- [ ] Rate each risk: 🔴 Critical / 🟠 High / 🟡 Medium / 🟢 Low
- [ ] For each 🔴 and 🟠 risk, recommend immediate action

### Step 8: Produce Exposure Matrix

Synthesise the scan into a structured exposure matrix.

## Output Format

```markdown
## Regulatory Risk Scan: [Business Name]

**Industry:** [sector]
**Activities:** [brief description of what the business does]
**Scale:** [revenue, employees, states]
**Scan date:** [today]

### Regulator Map

| Regulator | Applicable? | Legislation | Key Obligations | Compliance Status |
|---|---|---|---|---|
| ACCC | Yes — [why] | CCA, ACL | [consumer guarantees, misleading conduct, competition] | 🟢/🟡/🟠/🔴 |
| ASIC | Yes — [why] | Corps Act, ASIC Act | [reporting, directors' duties, licensing] | 🟢/🟡/🟠/🔴 |
| OAIC | Yes — [why] | Privacy Act, APPs | [collection, use, disclosure, NDB] | 🟢/🟡/🟠/🔴 |
| APRA | [Yes/No — why] | [relevant Act] | [prudential standards] | 🟢/🟡/🟠/🔴 |
| AUSTRAC | Yes — [why] | AML/CTF Act | [KYC, SMRs, TTRs, IFTIs] | 🟢/🟡/🟠/🔴 |
| ACMA | Yes — [why] | Spam Act, DNCR Act | [consent, unsubscribe, DNC compliance] | 🟢/🟡/🟠/🔴 |
| eSafety | [Yes/No — why] | Online Safety Act | [content moderation, complaints] | 🟢/🟡/🟠/🔴 |
| State Fair Trading | Yes — [which state] | State Fair Trading Act | [consumer complaints, licensing] | 🟢/🟡/🟠/🔴 |
| State WHS | Yes — [which state] | State WHS Act | [duty of care, notifiable incidents] | 🟢/🟡/🟠/🔴 |
| State EPA | [Yes/No — why] | State EP Act | [licences, emissions, waste] | 🟢/🟡/🟠/🔴 |

### Licence and Permit Register

| Requirement | Regulator | Held? | Current? | Expiry | Gap? |
|---|---|---|---|---|---|
| [Licence name] | [Regulator] | [Yes/No] | [Yes/No] | [date] | 🔴/🟢 |

### Mandatory Reporting Obligations

| Obligation | Regulator | Deadline | System in Place? | Gap? |
|---|---|---|---|---|
| [Report type] | [ASIC/OAIC/AUSTRAC/etc.] | [timing] | [Yes/No] | 🔴/🟡/🟢 |

### Recent Enforcement in Industry

| Regulator | Matter | Conduct | Outcome | Relevance |
|---|---|---|---|---|
| [Regulator] | [case name] | [summary] | [penalty/outcome] | [How similar is this to the business?] |

### Risk Heat Map

| Risk | Regulator | Severity | Likelihood | Rating | Recommended Action |
|---|---|---|---|---|---|
| [e.g., AML program gaps] | AUSTRAC | High | Medium | 🟠 | Commission independent AML/CTF audit |
| [e.g., misleading website claims] | ACCC | High | High | 🔴 | Review all marketing materials for s18 compliance |
| [e.g., no data breach response plan] | OAIC | High | High | 🔴 | Draft and implement NDB response plan |
| [e.g., unconsented email marketing] | ACMA | Medium | Medium | 🟡 | Implement consent management and unsubscribe |

### Top 5 Priority Actions

1. 🔴 [Highest priority action — with timeline and rationale]
2. 🔴 [Second priority]
3. 🟠 [Third priority]
4. 🟠 [Fourth priority]
5. 🟡 [Fifth priority]

### Regulators Not Previously Considered
- [List any regulators the business may not have been aware applied to them]

---

**This is not legal advice.** This is a regulatory exposure scan identifying
potential risk areas across the Australian regulatory landscape. The decision
to act — and how to act — is yours. Brief a regulatory solicitor for a formal
compliance review. Regulator penalties can be severe.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md` — Key Regulators table
- ACCC: https://www.accc.gov.au
- ASIC: https://asic.gov.au
- OAIC: https://www.oaic.gov.au
- APRA: https://www.apra.gov.au
- AUSTRAC: https://www.austrac.gov.au
- ACMA: https://www.acma.gov.au
- eSafety Commissioner: https://www.esafety.gov.au
- ASIC Reportable Situations Regime: https://asic.gov.au/regulatory-resources/financial-services/reportable-situations/
- OAIC Notifiable Data Breaches: https://www.oaic.gov.au/privacy/notifiable-data-breaches
- AUSTRAC Reporting: https://www.austrac.gov.au/business/reporting
- Competition and Consumer Act 2010: https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/
- Privacy Act 1988: https://www.austlii.edu.au/au/legis/cth/consol_act/pa1988108/
- AML/CTF Act 2006: https://www.austlii.edu.au/au/legis/cth/consol_act/aamlactfa2006759/
