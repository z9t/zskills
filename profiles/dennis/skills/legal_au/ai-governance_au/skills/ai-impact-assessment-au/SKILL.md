---
name: ai-impact-assessment-au
description: Algorithmic impact assessment framework adapted from Canada's AIA model to the Australian regulatory context. Covers the 8 AU AI Ethics Principles, Privacy Act PIA overlap, fairness and bias evaluation, transparency and contestability, accountability, reliability and safety, sector-specific overlays, and ongoing monitoring.
category: ai-governance
jurisdiction: au
version: "1.0"
last_updated: "2026-05-22"
author: Vibelaw
load_reference: none
future_reference: AI_GOVERNANCE.md (to be built — will provide consolidated overview of Australian AI regulatory framework)
---

# AI Impact Assessment (Australia)

## Purpose

This skill provides a structured framework for conducting an Algorithmic Impact Assessment (AIA) tailored to the Australian regulatory environment. Drawing on Canada's pioneering AIA framework (Directive on Automated Decision-Making) and adapted to Australian law, this assessment evaluates the risks, fairness, transparency, accountability, and reliability of AI systems before and after deployment. It is designed for use by privacy officers, risk and compliance professionals, in-house legal counsel, data scientists, and governance teams.

## Disclaimer

This skill provides general legal information only and does not constitute legal advice. Australian AI regulation is fragmented and rapidly evolving. The DITRDCA mandatory guardrails consultation (2024) indicates forthcoming legislative change that may introduce mandatory impact assessment requirements. Organisations should seek independent legal advice tailored to their specific circumstances. This skill does not create a solicitor-client relationship.

## Framework

### The Australian Regulatory Architecture

Australia's approach to AI governance relies on the interaction of existing laws with voluntary frameworks. An AI Impact Assessment under Australian conditions must evaluate compliance across multiple overlapping regimes:

1. **Privacy Act 1988 (Cth)** — APP 1.2 requires a Privacy Impact Assessment (PIA) for high privacy risk projects. An AIA can be conducted jointly with a PIA or as a standalone assessment that incorporates privacy analysis.
2. **Anti-discrimination legislation** — SDA, DDA, ADA, RDA prohibit discrimination on protected grounds, including indirect discrimination through algorithmic proxies.
3. **Australian Consumer Law (ACL)** — Section 18 prohibits misleading or deceptive conduct; s 54 provides a consumer guarantee of acceptable quality.
4. **Corporations Act 2001 (Cth)** — Directors' duties (ss 180-184) require due care and diligence, including in the adoption of AI systems. Poorly governed AI could expose directors to liability.
5. **Work Health and Safety Act 2011 (Cth)** — AI systems that affect worker safety, including psychosocial hazards from algorithmic management, may engage WHS duties.
6. **APRA CPS 230** — Operational risk management for financial services, including AI.
7. **NSW AI Assurance Framework** — Mandatory for NSW Government, influential as a model for other jurisdictions.
8. **AU AI Ethics Framework** — Eight voluntary principles provide the assessment criteria.

### Load Reference

None. A consolidated AI_GOVERNANCE.md reference has not yet been built. When available, it will provide a unified overview of the Australian AI regulatory framework with links to primary sources on AustLII and regulator websites.

## Assessment Protocol

### Phase 1: Scoping and Risk Classification

#### 1.1 System Description

Before assessing impact, document the AI system comprehensively:

- **Name, version, and vendor/developer.**
- **Intended purpose and actual use cases.**
- **The decision or output the system produces.**
- **The context in which the system operates** (e.g. government service delivery, financial services, healthcare, employment, law enforcement).
- **The population affected** — Who is subject to the system's decisions? Are vulnerable groups affected? (children, people with disability, Aboriginal and Torres Strait Islander peoples, non-English speakers, low-income individuals).

#### 1.2 Risk Classification

Classify the AI system using a three-tier risk model adapted from the EU AI Act and the NSW AI Assurance Framework:

**High Risk:**
- Decisions that have a legal or similarly significant effect on individuals (e.g. eligibility for credit, employment, insurance, social security, immigration, criminal justice, healthcare).
- Use of biometric identification or emotion recognition.
- Profiling of individuals that could result in discrimination.
- Systems whose failure could cause physical harm, significant financial loss, or serious privacy breaches.

**Medium Risk:**
- Decisions that affect access to services but have less severe consequences (e.g. content recommendation, customer service routing, marketing personalisation).
- Systems that inform but do not make decisions (decision support tools with human override).
- Systems processing personal information but not making decisions about individuals.

**Low Risk:**
- Internal productivity tools (e.g. code generation, document summarisation).
- Systems with no direct impact on individuals.
- Systems with full human oversight and trivial consequences.

#### 1.3 Stakeholder Identification

Identify all stakeholders who should be consulted:

- **Affected individuals and communities** — Especially where the system affects vulnerable or marginalised groups.
- **Internal stakeholders** — Business owners, data scientists, legal, compliance, privacy, IT security, HR (if the system affects employees).
- **External stakeholders** — Regulators (OAIC, APRA, ASIC, TGA), industry bodies, consumer advocacy groups.
- **Vendor or third-party developer** (if applicable).

### Phase 2: Assessment Against the 8 AU AI Ethics Principles

#### 2.1 Human-Centred Values

- Does the AI system serve human needs and respect human dignity?
- Has the intended purpose been validated against the needs of affected individuals?
- Does the system risk dehumanising or alienating the people it affects?
- Are affected individuals treated as ends in themselves, not merely as data points?

**Assessment prompt:** "How does this AI system advance human wellbeing, and what measures ensure it does not undermine human dignity or autonomy?"

#### 2.2 Fairness

This is the most legally significant principle under Australian discrimination law.

- **Training data bias:** Was the training data representative of the population the system serves? Under-representation of protected groups (e.g. women, people with disability, Aboriginal and Torres Strait Islander peoples) in training data can result in discriminatory outcomes.
- **Outcome bias:** Does the system produce systematically different outcomes for different demographic groups? Even if protected attributes are not used as inputs, proxy variables (postcode, browsing history, educational background) can encode protected attributes.
- **Indirect discrimination:** Under Australian law, a requirement, condition or practice that disadvantages people with a protected attribute is unlawful unless it is reasonable in all the circumstances. This applies to algorithmic decision-making.

**Assessment prompts:**
- "Has the training data been audited for representativeness across sex, race, disability, and age?"
- "Has the system been tested for differential outcomes across protected groups?"
- "What proxy variables could encode protected attributes?"
- "Is any disparate impact justifiable as a proportionate means of achieving a legitimate aim?"

**Relevant law:** SDA ss 5-7D, DDA ss 5-6, ADA s 14, RDA ss 9-10.

#### 2.3 Privacy Protection and Security

- **Personal information:** Does the system process personal information as defined by the Privacy Act 1988 (information or an opinion about an identified individual, or an individual who is reasonably identifiable)?
- **Sensitive information:** Does the system process sensitive information (health, race, political opinion, sexual orientation, biometric data)? APP 3.3 restricts collection of sensitive information.
- **Consent:** Was personal information collected with consent where required? Is the consent meaningful and informed?
- **Data minimisation:** Is the system collecting only the personal information reasonably necessary for its function?
- **Security:** Are there adequate security measures? Has a data breach response plan been prepared? The Notifiable Data Breaches scheme applies.
- **Privacy Impact Assessment overlap:** If a PIA has been conducted under APP 1.2, the AIA should reference and incorporate its findings. If no PIA has been conducted, the AIA should assess privacy risk as part of the overall impact assessment.

**Assessment prompt:** "Have we conducted a PIA that specifically addresses the privacy risks of this AI system? If not, should a joint PIA/AIA be conducted?"

#### 2.4 Reliability and Safety

- **Testing:** What testing was conducted before deployment? Accuracy, robustness, edge cases?
- **Failure modes:** What happens when the system fails? What are the consequences of false positives and false negatives?
- **Human-in-the-loop sufficiency:** Is the human oversight meaningful? Can the human override the AI decision? Does the human have sufficient information, time, and training to exercise meaningful oversight?
- **Monitoring:** How will the system be monitored post-deployment? Drift detection? Accuracy degradation? Bias emergence?
- **Adversarial robustness:** Can the system be manipulated? Prompt injection? Adversarial examples?

**Assessment prompt:** "Can we demonstrate that the system is sufficiently reliable for its intended use, that failure modes are understood, and that human oversight is not merely cosmetic?"

#### 2.5 Transparency and Explainability

This principle directly engages APP 1 (openness) and the OAIC's AI guidance.

- **Disclosure:** Are affected individuals told that AI is being used to make decisions about them? This is not just good practice — it is required by APP 1.2.
- **Explanation:** Can the organisation explain how the AI system reaches its decisions in plain language? The OAIC emphasises that explanations should be accessible to the affected individual, not just technically literate audiences.
- **Meaningful information:** What information is provided? Factors considered? Weight given to different factors? Whether the decision could have been different with different inputs?

**Assessment prompt:** "If an affected individual asks 'why was this decision made about me?', can we provide a meaningful answer?"

#### 2.6 Contestability

Contestability is the ability of affected individuals to challenge AI decisions. It is closely linked to procedural fairness (natural justice) in administrative law.

- **Challenge mechanism:** Is there a clear, accessible, and timely process for individuals to challenge AI decisions?
- **Human review:** Is there a right to human review? The OAIC considers that decisions with significant consequences should be subject to human review on request.
- **Remedies:** What remedies are available if a decision is found to be erroneous or unfair?
- **Burden of proof:** Is the burden on the individual to prove error, or on the organisation to demonstrate the decision was correct?

**Assessment prompt:** "Can an affected individual effectively challenge an AI decision, and is there a meaningful human review pathway?"

**Relevant law:** Procedural fairness obligations under administrative law (for government decisions); ACL consumer guarantees; industry ombudsman schemes (e.g. AFCA for financial services).

#### 2.7 Accountability

Accountability addresses who is responsible when AI causes harm.

- **Clear lines of responsibility:** Who is accountable? The business owner? The data science team? The vendor? Senior management? The board?
- **Directors' duties:** Under the *Corporations Act 2001*, directors must exercise their powers with due care and diligence (s 180). Approving or failing to oversee high-risk AI systems may breach this duty.
- **Liability for errors:** Who bears the loss if the AI makes a mistake? Vendor terms often disclaim liability. Is this risk accepted and documented?
- **Insurance:** Does the organisation's insurance cover AI-related losses? Many policies have not been tested against AI claims.
- **Regulatory accountability:** Which regulator would investigate an AI failure? OAIC (privacy), ASIC (financial services), ACCC (consumer), AHRC (discrimination)?

**Assessment prompt:** "If this AI system causes harm, who is accountable, and is that accountability documented, communicated, and supported by adequate insurance and governance?"

#### 2.8 Transparency (the Framework Principle — distinct from 2.5)

Note: The AU AI Ethics Framework lists "transparency and explainability" as one principle, but the framework document also refers to transparency in the sense of organisational openness about AI use. This overlaps with 2.5 above but extends to:

- **Public register:** For government, should the AI system be listed on a public register of automated decision-making?
- **Stakeholder engagement:** Have affected communities been consulted about the system's deployment?
- **Auditability:** Can the system be independently audited? Are logs maintained?

### Phase 3: Sector-Specific Overlay

#### 3.1 Health — TGA Software as a Medical Device

If the AI system is used for diagnosis, prognosis, monitoring, or treatment, it may be regulated as a medical device under the *Therapeutic Goods Act 1989*. The TGA's classification rules for software as a medical device (SaMD) should be consulted. Key questions:

- Does the software analyse patient data to make a clinical decision?
- Does it replace or supplement a clinician's judgment?
- What is the risk classification? (Class I, IIa, IIb, III)

#### 3.2 Financial Services — APRA CPS 230

For APRA-regulated entities:

- Is the AI system part of a critical operation? If so, it must be identified in the operational risk register.
- Has stress-testing been conducted?
- Is there a business continuity plan that accounts for AI failure?
- Does the system engage the *Corporations Act* requirements for financial advice (robo-advice)?

#### 3.3 Government — NSW AI Assurance Framework

For NSW Government agencies:

- Has the mandatory AI impact assessment been completed?
- Has the system been classified as high, medium, or low risk per the NSW framework?
- Has an independent assurance review been conducted?
- Is the system listed on the NSW AI register?

Other states and territories are developing equivalent frameworks. The Commonwealth government's DITRDCA consultation may result in a national framework.

#### 3.4 Employment

AI used in hiring, performance management, promotion, or termination decisions engages:

- Anti-discrimination law (SDA, DDA, ADA, RDA)
- Fair Work Act 2009 (Cth) — unfair dismissal, general protections
- Work Health and Safety Act 2011 (Cth) — psychosocial hazards from algorithmic management

### Phase 4: Documentation and Output

The AI Impact Assessment should be documented in a formal report containing:

1. **Executive summary** — High-level findings and risk classification.
2. **System description** — What the system does, how it works, who it affects.
3. **Risk classification** — High, medium, or low, with justification.
4. **Assessment against each of the 8 AU AI Ethics Principles** — With findings, evidence, and actionable recommendations.
5. **Sector-specific compliance** — Analysis of applicable sector rules.
6. **Stakeholder consultation summary** — Who was consulted and what feedback was received.
7. **Risk mitigation plan** — Specific actions, responsible persons, and timelines.
8. **Ongoing monitoring plan** — How the system will be monitored, review cadence, trigger events for reassessment.

### Phase 5: Ongoing Monitoring Plan

The AIA is not a one-time exercise. The monitoring plan should specify:

- **Review cadence** — Annual for low-risk, six-monthly for medium-risk, quarterly for high-risk.
- **Trigger events** — Reassessment required upon: material change to the system, regulatory change, data breach, bias finding, significant complaint.
- **Monitoring metrics** — Accuracy, fairness metrics (e.g. demographic parity, equalised odds), drift detection, complaint volume.
- **Responsible person** — Named individual accountable for monitoring and reassessment.

## Output Format

The AI Impact Assessment report should be structured as follows:

```
1. EXECUTIVE SUMMARY
   - Risk Classification: [High/Medium/Low]
   - Key Findings: [summary]
   - Recommendation: [Proceed / Proceed with Conditions / Do Not Proceed]

2. SYSTEM DESCRIPTION
   - [System details as described in Phase 1]

3. ASSESSMENT AGAINST AU AI ETHICS PRINCIPLES
   - 3.1 Human-Centred Values
   - 3.2 Fairness
   - 3.3 Privacy Protection and Security
   - 3.4 Reliability and Safety
   - 3.5 Transparency and Explainability
   - 3.6 Contestability
   - 3.7 Accountability
   - 3.8 Transparency (Organisational)

4. SECTOR-SPECIFIC COMPLIANCE
   - [Health / Financial Services / Government / Employment / Other]

5. PRIVACY IMPACT ASSESSMENT INTEGRATION
   - [PIA findings and cross-references]

6. STAKEHOLDER CONSULTATION
   - [Summary of consultations and feedback]

7. RISK MITIGATION PLAN
   | Risk | Likelihood | Impact | Mitigation | Responsible | Timeline |
   |------|-----------|--------|------------|-------------|----------|

8. ONGOING MONITORING PLAN
   | Metric | Method | Frequency | Responsible | Threshold |
   |--------|--------|-----------|-------------|-----------|

9. APPROVAL
   - Prepared by: [name, date]
   - Reviewed by: [name, date]
   - Approved by: [name, date]
```

## Australian Spelling and Terminology Notes

- Use "organisation" (not "organization")
- Use "authorised" (not "authorized")
- Use "licence" (noun) and "license" (verb)
- Use "judgment" (not "judgement") in legal contexts
- Statutory references: "Privacy Act 1988 (Cth)", "Competition and Consumer Act 2010 (Cth)"

## Key AustLII and Regulator Links

- Privacy Act 1988: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/pa1988108/
- OAIC AI Guidance: https://www.oaic.gov.au/consumer/data-responsibilities/artificial-intelligence
- Sex Discrimination Act 1984: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/sda1984209/
- Disability Discrimination Act 1992: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/dda1992264/
- Racial Discrimination Act 1975: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/rda1975147/
- Corporations Act 2001: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/ca2001172/
- AU AI Ethics Framework: https://www.industry.gov.au/publications/australias-artificial-intelligence-ethics-framework
- NSW AI Assurance Framework: https://www.digital.nsw.gov.au/policy/artificial-intelligence
- TGA Software as Medical Device: https://www.tga.gov.au/how-we-regulate/manufacturing/medical-devices/manufacture-medical-device/software-medical-device
