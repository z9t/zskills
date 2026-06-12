---
name: ai-compliance-scan-au
description: >
  Agent-side AI compliance scan — identifies AU regulatory exposure for AI
  deployment: Privacy Act (APP 1 automated decision-making), ACL s18 (misleading
  AI), discrimination law (algorithmic bias), APRA CPS 230 (financial services),
  OAIC AI guidance. Operational scanner for Australian AI governance. Use when
  deploying AI tools, or when user says "AI compliance check", "AI risk scan",
  "is our AI legal".
argument-hint: "[describe the AI system — what it does, what data it uses, who it affects, what sector]"
---

# AI Compliance Scan — Australian Regulatory Exposure (Agent-Side)

## ⚠️ Disclaimer

> **This is not legal advice.** I am an AI assistant, not a solicitor. This
> scan identifies potential regulatory exposure for AI deployment under
> Australian law. Australia has no standalone AI Act — regulation comes
> through existing laws (Privacy Act, ACL, discrimination law, sector rules).
> AI governance is a rapidly evolving area. Brief a solicitor before deploying
> AI systems that affect individuals' rights or involve personal information.

## What This Does

Scans AI deployment for Australian regulatory exposure. Checks Privacy Act
(APP 1 automated decision-making), ACL s18 (misleading AI outputs), anti-
discrimination law (algorithmic bias), sector-specific rules, and governance.

## Scan Protocol

### Step 1: AI Inventory

- [ ] **What AI systems are deployed or planned?**
  - Customer-facing (chatbots, recommendations, decisions about individuals)
  - Internal (HR screening, fraud detection, productivity tools)
  - Vendor-provided (third-party AI tools, cloud AI APIs)
  - Built in-house (bespoke models)

- [ ] **For each system, identify:**
  - Data inputs (personal information? training data source?)
  - Decision type (advisory/human-in-loop or fully automated?)
  - Affected individuals (customers, employees, public)
  - Sector (general, financial services, health, government, education)

### Step 2: Privacy Act (APP 1 — Openness and Transparency)

- [ ] **Does the privacy policy disclose use of AI/automated decision-making?**
  - APP 1 requires openness about how personal information is managed
  - OAIC expects disclosure of automated decision-making that affects individuals
  - [ ] Is disclosure clear, specific, and accessible? (Not buried in ToS)

- [ ] **Is personal information used in the AI system?**
  - [ ] Is it used for purposes within the collection purpose? (APP 6)
  - [ ] Is sensitive information involved? (Health, biometrics — higher bar)
  - [ ] Is data shared with a third-party AI vendor? (APP 8 cross-border — where
    is the vendor's infrastructure? AU discloser remains accountable)

- [ ] **Does the AI system create personal information?**
  - AI-generated profiles, scores, predictions about individuals → may be
    "personal information" if the individual is identifiable
  - OAIC guidance: AI inferences about individuals are likely personal info

### Step 3: Privacy Act (APP 12 — Access and Correction)

- [ ] **Can individuals access AI-generated decisions about them?**
  - If the AI decision is based on personal information, APP 12 access right applies
  - [ ] Can individuals challenge AI decisions? (Contestability — OAIC principle)
  - [ ] Is there a human review pathway?

### Step 4: ACL s18 — Misleading or Deceptive Conduct

- [ ] **Could AI-generated outputs mislead?**
  - AI hallucinations presented as fact → ACL s18 risk (strict liability, no intent needed)
  - AI recommendations that are incorrect or biased → same
  - [ ] Is AI output clearly labelled as AI-generated?
  - [ ] Are accuracy disclaimers prominent? (But note: disclaimer doesn't fix a
    misleading dominant impression — ACCC v TPG)

- [ ] **Is AI used in customer-facing claims?**
  - AI-generated product descriptions, marketing, comparisons → s18 risk
  - AI chatbots making representations about products → s18 risk (attributed to the business)

### Step 5: Discrimination Law

- [ ] **Does the AI system make decisions about individuals?**
  - Hiring/screening → DDA (disability), SDA (sex, pregnancy), ADA (age), RDA (race)
  - Lending/credit → same, plus responsible lending obligations
  - Insurance → DDA (disability discrimination in insurance is exempt in some
    circumstances, but algorithmic bias still risky)
  - Policing/justice → RDA (racial profiling risk — high scrutiny)

- [ ] **Has the AI been tested for bias?**
  - [ ] Training data: does it reflect historical biases?
  - [ ] Outcomes: do different demographic groups receive different results?
  - [ ] Proxy discrimination: does the model use variables that correlate with
    protected characteristics? (Postcode → race, browsing history → age)

- [ ] **Indirect discrimination risk:** Even if AI doesn't use protected
  characteristics directly, neutral rules that disproportionately disadvantage
  protected groups can be indirect discrimination (s6 DDA, s9 RDA)

### Step 6: Sector-Specific Rules

- [ ] **Financial services (APRA CPS 230):**
  - AI used in critical operations → must be identified, stress-tested
  - Material service provider (AI vendor) → due diligence, contractual protections
  - [ ] Has the AI system been notified to APRA if it's critical?

- [ ] **Health (TGA):**
  - AI used for diagnosis, treatment recommendation, triage → may be a medical
    device (SaMD — software as medical device)
  - [ ] Check TGA classification. Unregistered medical devices cannot be supplied

- [ ] **Government (NSW AI Framework):**
  - Mandatory for NSW government agencies since 2022
  - AI Assurance Framework: risk classification, impact assessment, human review
  - [ ] Has the mandatory AI assessment been completed?

### Step 7: Data Handling

- [ ] **Where is data processed?**
  - Australia? → APP 8 not triggered but APP 11 (security) still applies
  - Offshore? → APP 8 cross-border. AU discloser remains accountable. Contractual
    protections with vendor required

- [ ] **Is user data used to train/improve the model?**
  - Must be disclosed to users (APP 1, APP 6)
  - If no disclosure → OAIC risk. Consent may be required
  - [ ] Check vendor terms: OpenAI, Anthropic, etc. have different policies on
    using customer data for training (API vs consumer products)

- [ ] **Can customer data be deleted from the model?**
  - Currently technically difficult for most LLMs
  - Privacy Act reform proposals include a right to erasure (limited form)
  - [ ] Flag: if you can't delete data from the model, this conflicts with
    deletion obligations

### Step 8: Governance

- [ ] **Does the organisation have an AI policy?**
  - Approved tools list?
  - Prohibited use cases?
  - Data handling rules (no customer PI in public models)?
  - Human oversight requirements?

- [ ] **Is there an AI risk register?**
  - Documented AI systems, risks, mitigations
  - Regular review cycle

- [ ] **Has staff been trained on AI risks?**
  - Privacy risks of inputting customer data
  - Hallucination/accuracy risks
  - Copyright risks of AI-generated content

- [ ] **Is there a breach response plan for AI incidents?**
  - AI generates harmful/misleading content → who responds?
  - AI vendor data breach → NDB scheme notification?
  - AI bias incident → who investigates?

### Step 9: Red Flags

🔴 Customer-facing decisions without human oversight (lending, hiring, insurance)
🔴 Training/fine-tuning on personal information without consent
🔴 AI-generated content presented as factual without verification
🔴 Vendor model trained on user inputs (OpenAI doesn't; check others)
🔴 No contestability mechanism for AI decisions
🔴 Health/safety applications without TGA classification check
🔴 Government AI use without NSW AI Framework compliance
🔴 Children's data involved (OAIC Children's Privacy Code developing)

## Output Format

```markdown
## AI Compliance Scan

**AI System:** [name/description]
**Provider:** [in-house / vendor — name]
**Sector:** [general / financial services / health / government]

### Regulatory Exposure Matrix

| Regulator | Law | Risk | Basis |
|---|---|---|---|
| OAIC | Privacy Act — APP 1, 8 | 🟠 Medium | Personal info sent to offshore AI vendor without clear disclosure |
| ACCC | ACL s18 | 🟡 Low | AI outputs labelled, human review before publication |
| AHRC | DDA | 🔴 High | AI screening tool uses proxy for disability — no bias testing |

### Privacy
- [X] APP 1 disclosure: [present/missing/inadequate]
- [X] APP 8 cross-border: [vendor location, contractual protections]
- [X] Training data consent: [PI used? Consent?]
- [X] Access/contestability: [can individuals challenge AI decisions?]

### Misleading Conduct
- [X] AI output labelling: [clearly AI / not disclosed]
- [X] Accuracy verification: [human review / automated / none]
- [X] Disclaimers: [present / missing — are they prominent enough?]

### Discrimination
- [X] Bias testing: [conducted? when? results?]
- [X] Proxy variables: [any variables that correlate with protected characteristics?]
- [X] Outcome monitoring: [ongoing / one-off / none]

### Sector Rules
- [ ] [APRA CPS 230 / TGA SaMD / NSW AI Framework — as applicable]

### Governance
- [ ] AI policy: [exists / draft / none]
- [ ] AI risk register: [exists / none]
- [ ] Staff training: [conducted / planned / none]
- [ ] Breach response plan: [exists / none]

### Recommendations
1. 🔴 [Critical fix]
2. 🟠 [Important fix]
3. 🟡 [Improvement]

---

**This is not legal advice.** AI regulation in Australia is evolving rapidly.
Brief a solicitor before deploying AI systems that affect individuals' rights.
```

## Reference

- Privacy Act 1988 (Cth) — APP 1, APP 6, APP 8, APP 12
- Competition and Consumer Act 2010 (Cth) — Schedule 2 (ACL) s18
- Disability Discrimination Act 1992 (Cth), Sex Discrimination Act 1984 (Cth)
- APRA Prudential Standard CPS 230
- OAIC AI guidance: https://www.oaic.gov.au
- NSW AI Assurance Framework: https://www.digital.nsw.gov.au
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
