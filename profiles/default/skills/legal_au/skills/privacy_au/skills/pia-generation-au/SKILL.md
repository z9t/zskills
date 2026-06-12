---
name: pia-generation-au
description: >
  Australian Privacy Impact Assessment (PIA) generation under the OAIC
  template — APP 1.2 compliance, project data flows, all 13 APPs, risk
  assessment, recommendations, sign-off. Covers PIA triggers (new
  technology, outsourcing, AI/ADM, biometrics, sensitive information),
  privacy by design, NDB scheme interaction, and post-2024 reform
  considerations including the fair and reasonable test. For Australian
  businesses and government agencies undertaking new data initiatives.
  Use when someone says "do a PIA", "privacy impact assessment",
  "privacy by design review", or "APP 1.2 assessment".
argument-hint: "[describe the project, system, or data handling change]"
---

# Privacy Impact Assessment (Australia)

## Purpose

A Privacy Impact Assessment is not optional box-ticking under Australian
law — it is a core obligation under APP 1.2, which requires APP entities
to take *reasonable steps* to implement practices, procedures, and systems
that ensure compliance with the APPs. The OAIC has made clear that a PIA
is the best evidence of those reasonable steps for any new or changed
data handling.

**The goal:** produce a structured PIA that the OAIC would consider
adequate if it came knocking — one that genuinely interrogates the privacy
risks of the project rather than justifying a foregone conclusion.

## Load the Reference

Before generating, read:

1. `/Users/max/Code/vibelaw/au/reference/INTERNET_DIGITAL_PRIVACY.md` →
   Privacy Act 1988, all 13 APPs, NDB scheme, OAIC guidance
2. The practice profile at `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md`
   → `## Privacy posture`, `## Data handling`, `## Breach response`

If the practice profile doesn't exist, say:

> I need your privacy posture before I can run a meaningful PIA.
> Run the cold-start interview or tell me:
> - Your annual turnover (APP entity threshold at $3M)
> - Your sector (health, finance, government, general commercial)
> - Whether you have an existing privacy management framework
> - Whether you've done a PIA before
> - Your data breach response plan status
>
> I'll calibrate the PIA from there.

## When a PIA Is Required

Under APP 1.2 and OAIC guidance, a PIA should be conducted before:

### Mandatory / Strongly Indicated Triggers

- **New project handling personal information** — any new system, process,
  or initiative that collects, uses, or discloses personal information
- **New technology deployment** — cloud migration, AI/ML systems, biometrics,
  IoT devices, facial recognition, location tracking, behavioural analytics
- **Change to data handling practices** — new purpose for existing data,
  new disclosure recipients, new collection methods
- **Outsourcing or offshoring** — engaging a service provider that will
  handle personal information, especially cross-border (APP 8 trigger)
- **Sensitive information** — health, biometrics, genetic information,
  criminal record, political opinions, religious beliefs, sexual orientation,
  trade union membership. APP 3.3 imposes higher collection standards
- **AI and automated decision-making** — the OAIC is actively scrutinising
  ADM under the existing APPs. A PIA is essential before deploying any
  system that makes decisions about individuals without human intervention
- **Cross-border disclosure** — any personal information sent offshore
  triggers APP 8 accountability
- **New collection purpose** — using existing data for a new purpose
  requires APP 6 assessment (secondary purpose test)

### Government-Specific Triggers

- **Australian Government agencies** — PIAs are mandatory under the
  Australian Government Agencies Privacy Code (Privacy (Australian
  Government Agencies — Governance) APP Code 2017). Section 4 requires
  agencies to conduct a PIA for all "high privacy risk projects"
- **Contractors to government** — contractual obligations often require
  PIAs. Check the Commonwealth Contracting Suite and the Department of
  Finance's privacy requirements

### Good Practice Triggers (Pre-emptive)

- **Legacy system review** — if you haven't done a PIA on existing
  systems, retrospective PIAs identify accumulated risk
- **Pre-investment diligence** — before acquiring a business that holds
  personal information
- **Privacy reform readiness** — the 2024 amendments are changing the
  landscape. A PIA now helps identify what needs to change when the
  fair and reasonable test and right to erasure come into force

## The OAIC PIA Template — Structured Framework

The OAIC has published a PIA guide and e-learning module, but does not
mandate a single rigid template. However, the following structure reflects
OAIC expectations and is defensible if reviewed. Generate the PIA in
this order:

### 1. Project Description

Describe the project in sufficient detail that an OAIC investigator
could understand what is happening without prior knowledge:

- **Project name and owner** — who is accountable
- **Business case** — why is this being done? What problem does it solve?
- **Scope** — what is in and out of scope for this PIA
- **Timeline** — when is go-live, when will personal information start
  flowing
- **Stakeholders** — internal owners, external vendors, affected individuals
- **Regulatory context** — sector-specific obligations beyond the APPs
  (My Health Record Act, Telecommunications Act, state privacy laws,
  credit reporting under Part IIIA)

### 2. Data Flows — Map Everything

This is the most important section. If you get the data flows wrong,
everything downstream is wrong.

**Information to be collected:**
For each data element, document:
- What personal information is collected (be specific — name, email, IP
  address, device ID, biometric template, health data, location data,
  behavioural data, inferred data)
- Whether it includes sensitive information (APP 3.3)
- Whether it includes information about children or vulnerable persons

**Collection method:**
- How is it collected — directly from the individual, from a third party,
  by observation/tracking, by inference/derivation
- At what point is APP 5 notification provided

**Data storage and security:**
- Where is data stored — onshore (which data centre), offshore (which
  jurisdictions), hybrid
- Security controls — encryption at rest and in transit, access controls,
  network segmentation, logging and monitoring

**Use and disclosure:**
- Primary purpose (APP 6.1)
- Any secondary purposes (APP 6.2 — consent, related purpose, direct
  marketing under APP 7, required/authorised by law)
- All disclosure recipients — internal teams, external service providers,
  overseas recipients, government agencies
- For each disclosure: purpose, legal basis, data elements shared,
  recipient's privacy obligations

**Retention and destruction:**
- Retention period and justification (APP 11.2)
- Destruction or de-identification method
- Data lifecycle from collection to deletion

### 3. APP Compliance Assessment — All 13 APPs

Run each APP against the project. Not all will be equally relevant, but
the OAIC expects a systematic check.

| APP | Principle | Applicable? | Assessment |
|---|---|---|---|
| APP 1 | Open and transparent management | Yes / No | [Does the project have a privacy policy? Is it accessible? Does the entity have a privacy management framework?] |
| APP 2 | Anonymity and pseudonymity | | [Can individuals interact anonymously? If not, why not?] |
| APP 3 | Collection of solicited personal information | | [Is collection necessary? Sensitive information — consent obtained? Collection notices at point of collection?] |
| APP 4 | Dealing with unsolicited personal information | | [Does the project receive unsolicited PI? If so, what happens to it?] |
| APP 5 | Notification of collection | | [Are individuals told: what is collected, why, who it goes to, how to access/correct, complaints to OAIC?] |
| APP 6 | Use or disclosure | | [Is data used only for primary purpose? Any secondary uses — are they permitted?] |
| APP 7 | Direct marketing | | [Will data be used for marketing? Is opt-out provided? Sensitive info used?] |
| APP 8 | Cross-border disclosure | | [Any data sent offshore? Reasonable steps taken? DPA in place? Consent exception?] |
| APP 9 | Adoption, use or disclosure of government-related identifiers | | [Using TFNs, Medicare numbers, driver licence numbers as identifiers?] |
| APP 10 | Quality of personal information | | [How is accuracy ensured? Correction mechanism?] |
| APP 11 | Security of personal information | | [Reasonable steps? Encryption, access controls, breach detection? Destruction when unneeded?] |
| APP 12 | Access to personal information | | [Can individuals request access? Process defined? Response timeframe?] |
| APP 13 | Correction of personal information | | [Can individuals correct errors? Process defined? Notification to recipients?] |

For each APP that raises an issue, document:
- The gap or risk
- The severity (low / medium / high / critical)
- The proposed mitigation
- Whether the residual risk is acceptable

### 4. NDB Scheme Interaction — Pre-emptive Breach Risk Reduction

A PIA is the best opportunity to identify breach risks before they
materialise. The OAIC has explicitly stated that a PIA is a "reasonable
step" for breach prevention under APP 11 and the NDB scheme.

For each data flow, assess:

- **What could go wrong?** — unauthorised access (internal and external),
  accidental loss, system compromise, human error, vendor breach
- **What is the harm if it does?** — financial, reputational, psychological,
  physical (particularly for sensitive information)
- **Would a breach be "eligible" under the NDB scheme?** — i.e., likely
  to result in serious harm. If yes, the existing breach response plan
  must cover this data flow
- **Detection capability:** can you tell if this data flow is compromised?
  If not, the PIA should recommend monitoring/logging improvements
- **Response readiness:** if a breach occurs in this data flow, does your
  existing NDB response plan cover it? Does the plan account for 30-day
  assessment clock from awareness, OAIC notification, individual
  notification, and statement content under s26WK?

Output: a breach risk register specific to this project, integrated
with the entity's existing NDB response plan.

### 5. Privacy by Design — Embedding into Architecture

Privacy by design is not a statutory requirement in Australia (unlike
GDPR Art 25), but the OAIC strongly endorses it and APP 1.2 effectively
requires it — you cannot take "reasonable steps" without considering
privacy at the design stage.

For each data handling element, ask:

- **Data minimisation:** are you collecting only what is necessary?
  Can you de-identify or aggregate instead?
- **Purpose specification:** is the purpose defined before collection?
  Could the data be used for an unstated purpose later?
- **Collection limitation:** are collection methods proportionate?
  Is consent obtained where required?
- **Use limitation:** are access controls and policies in place to
  prevent function creep?
- **Security:** is security designed in, not bolted on? Are you following
  ASD Essential Eight (for government) or ISO 27001 (for commercial)?
- **Retention:** is automatic deletion built in? Are retention periods
  enforced by system controls, not just policy?
- **Transparency:** can individuals see what data you hold and how it
  is used? Are privacy notices accessible at the point of collection?
- **Individual participation:** can individuals access and correct their
  data? Is the process automated or manual?
- **Accountability:** is there a named privacy owner for this project?
  Is there executive sign-off?

### 6. Risk Assessment and Mitigation

For each identified risk:

- **Risk description** — what could happen
- **Likelihood** — rare / unlikely / possible / likely / almost certain
- **Impact** — negligible / minor / moderate / major / severe
- **Risk rating** — low / medium / high / critical
- **Existing controls** — what is already in place
- **Proposed additional controls** — what else should be done
- **Residual risk** — after controls, is the risk acceptable?
- **Risk owner** — who is accountable for this control

### 7. Post-2024 Reform Considerations

The Privacy Legislation Amendment Bill 2024 introduces several changes
that should be addressed in a forward-looking PIA:

**Fair and reasonable test:**
A new overarching obligation will require APP entities to ensure that
their collection, use, and disclosure of personal information is fair
and reasonable in the circumstances. This goes beyond the existing
purpose-limitation model.

PIA implications:
- For each data handling practice, ask: is this fair? Would a reasonable
  person expect this? Is it proportionate to the benefit?
- Over-collection, hidden uses, and exploitative practices (e.g.,
  dark patterns in consent) will fail this test
- Document the fairness rationale for each data handling element

**Right to erasure (limited):**
Australia is introducing a limited right to erasure — narrower than
GDPR Art 17 but broader than the current APP 13 (correction only).

PIA implications:
- Does the system architecture support deletion of individual records?
- Are there technical constraints on deletion (e.g., blockchain,
  append-only logs)?
- If deletion is not possible, is de-identification adequate?

**Automated decision-making transparency:**
New requirements for transparency about automated decisions with
significant effects on individuals.

PIA implications:
- Does the project involve ADM? If yes, can individuals obtain
  meaningful information about the logic involved?
- Is there a right to human intervention? If not, is that defensible?
- Is the ADM system tested for bias and accuracy before deployment?

**Children's privacy code:**
The OAIC is developing a children's privacy code under the Online
Safety Act and Privacy Act reforms.

PIA implications:
- Does the project involve collection from individuals under 18?
- Are age-appropriate privacy notices provided?
- Is parental consent required for under-16s? (Likely direction of
  reform — align with UK Age Appropriate Design Code as best practice)

**Statutory tort for serious invasion of privacy:**
A new cause of action is being introduced — individuals will be able
to sue for serious invasions of privacy without proving financial loss.

PIA implications:
- The risk profile of privacy-invasive projects increases materially
- PIA documentation becomes even more important as evidence of
  reasonable conduct

### 8. Recommendations

Prioritised, actionable recommendations:

- **Critical:** must be implemented before go-live. These are deal-breakers —
  the project should not proceed until resolved
- **Important:** should be implemented before go-live or within an agreed
  timeframe post-launch
- **Desirable:** improvements that reduce residual risk but do not block
  launch

Each recommendation should include:
- What needs to happen
- Who is responsible
- Timeline
- How completion will be verified

### 9. Sign-Off

The PIA must be signed off by:

- **Project owner** — acknowledges that the PIA accurately describes the
  project and data flows
- **Privacy officer / DPO** (or equivalent) — confirms that the privacy
  analysis is sound and recommendations are appropriate
- **Senior executive** (CEO, CTO, or equivalent) — accepts the residual
  risk and authorises the project to proceed (with conditions if
  recommendations are not yet implemented)

If the PIA identifies residual risks that are not being mitigated,
the sign-off should explicitly record the decision not to mitigate
and the rationale — this is important if the OAIC later investigates.

## Output Format

```markdown
## Privacy Impact Assessment: [Project Name]

**Date:** [today]
**Version:** [1.0 / draft for review / final]
**APP entity:** Yes / No
**OAIC reference:** Privacy Act 1988, APP 1.2, APP 8, APP 11, NDB scheme
**PIA trigger:** [new project / new technology / outsourcing / ADM / other]

---

### 1. Project Description

[Detailed description — what, why, when, who]

### 2. Data Flows

#### 2.1 Data Inventory

| Data Element | Category | Sensitive? | Source | Collection Method |
|---|---|---|---|---|
| [name] | [personal / sensitive] | Yes / No | [individual / 3rd party / inferred] | [direct / automatic / derived] |

#### 2.2 Data Flow Diagram

```mermaid
graph TD
    A[Individual] -->|Provides data| B[Collection Point]
    B -->|Stores| C[Database - AU Sydney]
    B -->|Sends| D[Processor - US Virginia]
    D -->|Returns results| B
    C -->|Deletes after 7 years| E[Archive]
```

[Provide a Mermaid diagram covering all data flows — collection, storage,
processing, disclosure, deletion]

#### 2.3 Disclosure Register

| Recipient | Jurisdiction | Data Shared | Purpose | APP 8 DPA? |
|---|---|---|---|---|
| [vendor name] | [country] | [data elements] | [purpose] | Yes / No / N/A |

### 3. APP Compliance Table

| APP | Status | Risk | Finding and Mitigation |
|---|---|---|---|
| APP 1 | ✓ / ⚠️ / ✗ | Low/Med/High/Critical | [assessment, gap, proposed fix] |
| APP 3 | | | |
| ... (all 13 APPs) | | | |

### 4. Breach Risk Register (NDB Interaction)

| Data Flow | Breach Scenario | Eligible? | Existing Controls | Gap |
|---|---|---|---|---|
| [flow] | [what could happen] | Yes/No/Maybe | [controls] | [what's missing] |

### 5. Privacy by Design Assessment

| Principle | Status | Notes |
|---|---|---|
| Data minimisation | ✓ / ⚠️ / ✗ | |
| Purpose specification | | |
| Collection limitation | | |
| Use limitation | | |
| Security (APP 11 + ASD E8) | | |
| Retention (APP 11.2) | | |
| Transparency (APP 5) | | |
| Access and correction (APP 12, 13) | | |
| Accountability | | |

### 6. Risk Register

| # | Risk | Likelihood | Impact | Rating | Mitigation | Residual Risk | Owner |
|---|---|---|---|---|---|---|---|
| 1 | [description] | [rating] | [rating] | L/M/H/C | [controls] | L/M/H/C | [name] |

### 7. Reform Readiness

| 2024 Reform | Impact on Project | Action Required |
|---|---|---|
| Fair and reasonable test | [assessment] | [action or N/A] |
| Right to erasure | [assessment] | [action or N/A] |
| ADM transparency | [assessment] | [action or N/A] |
| Children's privacy code | [assessment] | [action or N/A] |
| Statutory tort | [assessment] | [action or N/A] |

### 8. Recommendations

| # | Priority | Recommendation | Owner | Due |
|---|---|---|---|---|
| 1 | 🔴 Critical | [action] | [name] | [date] |
| 2 | 🟠 Important | [action] | [name] | [date] |
| 3 | 🟡 Desirable | [action] | [name] | [date] |

### 9. Sign-Off

| Role | Name | Signature | Date |
|---|---|---|---|
| Project Owner | [name] | | |
| Privacy Officer | [name] | | |
| Senior Executive | [name] | | |

---

**This is not legal advice.** This PIA is a privacy risk assessment
conducted against the Privacy Act 1988 (Cth), the Australian Privacy
Principles, and OAIC guidance. It should be reviewed by your solicitor
and updated as the project evolves and privacy law reforms progress.
```

## PIA vs GDPR DPIA — Quick Comparison

| Element | GDPR DPIA (Art 35) | Australia PIA (APP 1.2) |
|---|---|---|
| Legal basis | Mandatory for high-risk processing | Required as "reasonable step" — not explicitly mandatory but OAIC expects it |
| Triggers | Art 35(3) lists specific triggers | OAIC guidance — new tech, sensitive info, ADM, outsourcing |
| Template | EDPB guidelines prescribe structure | OAIC guide recommendations — no rigid template |
| Consultation | Must consult DPO, seek individual views where appropriate | Not prescribed, but best practice |
| Prior consultation | Must consult supervisory authority if high residual risk | No equivalent — but OAIC may investigate if things go wrong |
| Publication | Encouraged (at least summary) | Encouraged for transparency (APP 1) |
| Enforcement | Fines up to 4% global turnover | OAIC investigation, enforceable undertakings, s13G penalties up to $2.22M |

## Reference

- Privacy Act 1988 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1988108/
- APP 1.2 — Open and transparent management of personal information
- OAIC PIA Guide: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/privacy-impact-assessments
- OAIC PIA e-learning: https://www.oaic.gov.au/privacy/privacy-for-agencies/privacy-impact-assessments
- Australian Government Agencies Privacy Code 2017: https://www.legislation.gov.au/F2017L01041
- ASD Essential Eight: https://www.cyber.gov.au/resources-business-and-government/essential-cyber-security/essential-eight
- Privacy Legislation Amendment Bill 2024 — Explanatory Memorandum
- `/Users/max/Code/vibelaw/au/reference/INTERNET_DIGITAL_PRIVACY.md`
- `~/.claude/plugins/config/legal_au/privacy/CLAUDE.md` (practice profile)
