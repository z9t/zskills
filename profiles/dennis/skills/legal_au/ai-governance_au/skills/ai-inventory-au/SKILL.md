---
name: ai-inventory-au
description: Audit AI tools and automated decision-making systems in use by an Australian organisation. Covers Privacy Act 1988 (APP 1), OAIC AI guidance, APRA CPS 230, discrimination law, sector-specific rules, vendor due diligence, governance, training, and sunsetting.
category: ai-governance
jurisdiction: au
version: "1.0"
last_updated: "2026-05-22"
author: Vibelaw
load_reference: none
future_reference: AI_GOVERNANCE.md (to be built — will provide consolidated overview of Australian AI regulatory framework)
---

# AI Inventory (Australia)

## Purpose

This skill guides a systematic audit of all artificial intelligence tools and automated decision-making (ADM) systems currently in use by an Australian organisation. The inventory serves as the foundational document for AI governance, enabling an organisation to understand its AI exposure, identify regulatory obligations under Australian law, and prioritise risk mitigation. It is designed for use by legal and compliance teams, risk managers, privacy officers, and governance professionals operating in the Australian regulatory environment.

## Disclaimer

This skill provides general legal information only and does not constitute legal advice. Australian AI regulation is fragmented across multiple statutes, regulatory guidance documents, and sector-specific frameworks. The law is evolving rapidly, with the DITRDCA consultation on mandatory guardrails for AI (2024) indicating forthcoming legislative change. Organisations should seek independent legal advice tailored to their specific circumstances. This skill does not create a solicitor-client relationship.

## Framework

### Regulatory Context

Australia does not have a standalone AI Act equivalent to the European Union's Artificial Intelligence Act. Instead, AI governance is effected through the interaction of existing laws with voluntary and sector-specific frameworks:

1. **Privacy Act 1988 (Cth)** — Australian Privacy Principle (APP) 1 (open and transparent management of personal information) requires organisations to disclose their use of automated decision-making in privacy policies. The OAIC has published detailed guidance on AI and privacy, emphasising fairness, explainability, and contestability.

2. **Competition and Consumer Act 2010 (Cth), Schedule 2 — Australian Consumer Law (ACL)** — Section 18 prohibits misleading or deceptive conduct. AI-generated claims, representations, or content that is inaccurate or misleading may breach the ACL.

3. **Copyright Act 1968 (Cth)** — The use of copyright material in AI training data raises unresolved questions under Australian law. There is no clear Australian position on whether the fair dealing exceptions cover commercial AI training.

4. **Anti-discrimination legislation** — The *Sex Discrimination Act 1984* (SDA), *Disability Discrimination Act 1992* (DDA), *Age Discrimination Act 2004* (ADA), and *Racial Discrimination Act 1975* (RDA) each apply to algorithmic discrimination where an AI system makes decisions on prohibited grounds.

5. **Online Safety Act 2021 (Cth)** — AI-generated harmful content, including deepfakes and cyber-abuse material, may fall within the eSafety Commissioner's regulatory remit.

6. **APRA CPS 230 Operational Risk Management** — Applies to APRA-regulated entities (banks, insurers, superannuation funds). Requires identification and stress-testing of critical operations, including AI systems used in financial services.

7. **AU AI Ethics Framework** — Eight voluntary principles published by the Department of Industry, Science and Resources: human-centred values, fairness, privacy protection and security, reliability and safety, transparency and explainability, contestability, and accountability.

8. **NSW AI Assurance Framework** — Mandatory for NSW Government agencies since 2022. Requires risk classification, impact assessments, and assurance reviews for AI systems used in government decision-making.

9. **DITRDCA Mandatory Guardrails Consultation (2024)** — The Australian Government is consulting on mandatory guardrails for AI in high-risk settings. No legislation has been enacted, but organisations should monitor developments.

### Load Reference

None. A consolidated AI_GOVERNANCE.md reference has not yet been built. When available, it will provide a unified overview of the Australian AI regulatory framework with links to primary sources on AustLII and regulator websites.

## AI Inventory Audit Protocol

### Step 1: Define the Scope

The inventory should cover all AI and automated decision-making systems used by the organisation, including:

- **Internally developed AI** — Models, algorithms, or systems built by the organisation's data science, engineering, or IT teams.
- **Third-party AI tools** — SaaS products, APIs, embedded AI features in enterprise software (e.g. Microsoft Copilot, Salesforce Einstein), and open-source models.
- **Shadow AI** — AI tools adopted by individual employees or teams without formal procurement or IT approval (e.g. staff using ChatGPT with organisational data).
- **Automated decision-making** — Any system that makes decisions, recommendations, or predictions about individuals without meaningful human intervention, including rules-based systems and machine learning models.

### Step 2: Identify AI Systems

For each AI system identified, collect the following data points:

#### System Identification
- **System name and version** — Unique identifier for the AI system.
- **Vendor or developer** — Internal team or external vendor.
- **Date of deployment** — When the system was first put into use.
- **Business owner** — The individual or team responsible for the system.
- **Procurement path** — How the system was acquired (formal procurement, free trial, individual subscription).

#### Purpose and Use Case
- **Intended purpose** — What the system is designed to do.
- **Actual use cases** — How the system is used in practice (which may differ from the intended purpose).
- **Decisions made** — Does the system make, recommend, or inform decisions about individuals? If so, what kinds of decisions (hiring, lending, insurance, policing, healthcare, education, content moderation)?
- **Decision significance** — What is the impact on affected individuals? Classify as low, medium, or high.

#### Data Inputs
- **Input data sources** — Where does the data come from? Internal databases, third-party data brokers, user-provided data, public datasets?
- **Data types** — Does the system process personal information (as defined in the Privacy Act 1988)? Sensitive information? Health information? Credit information? Tax file numbers?
- **Training data provenance** — For machine learning models, what data was used for training? Was the training data lawfully obtained? Is there any copyright risk?
- **Real-time vs batch processing** — Does the system process data in real time or in batch?

#### Decision Outputs
- **Output type** — Score, classification, recommendation, prediction, generated content?
- **Output recipient** — Who receives the output? The individual? A human decision-maker? Another system?
- **Human oversight** — Is there a human in the loop, on the loop, or no human oversight?
- **Automation level** — Fully automated, partial automation with human review, decision support only.

#### Technical Details
- **Model type** — Rules-based, regression, decision tree, neural network, large language model, etc.
- **Explainability** — Is the model interpretable? Can decisions be explained to affected individuals?
- **Testing and validation** — What testing was conducted before deployment? Bias testing? Accuracy testing?
- **Monitoring** — Is the system monitored post-deployment for drift, accuracy degradation, or bias?

### Step 3: Regulatory Obligations Mapping

For each AI system in the inventory, map the applicable Australian legal obligations:

#### Privacy Act 1988 — APP 1 (Openness and Transparency)

The OAIC considers that APP 1.2 requires an organisation's privacy policy to disclose whether it uses automated decision-making, the kinds of decisions made by automated means, and the personal information used in those processes. The inventory should flag any AI system that:

- Uses personal information to make automated decisions about individuals.
- Is not disclosed in the organisation's privacy policy.
- Lacks a mechanism for individuals to seek human review of automated decisions.

**Action:** For each flagged system, ensure the privacy policy is updated and that affected individuals have a clear pathway to contest automated decisions.

**OAIC AI Guidance Reference:** The OAIC's *Guide to AI and Privacy* (2023) recommends that organisations conduct a Privacy Impact Assessment (PIA) before deploying AI systems that handle personal information, maintain records of AI decision-making logic, and ensure individuals are informed about how their personal information is used in AI systems.

#### APRA CPS 230 — Operational Risk Management (Financial Services)

For APRA-regulated entities, CPS 230 requires:

- Identification of critical operations (those that, if disrupted, would materially impact beneficiaries or the entity's viability).
- Stress-testing of critical operations, including those involving AI.
- Maintenance of an operational risk register that includes AI systems.
- Business continuity planning that accounts for AI system failure.

**Action:** For each AI system that supports or performs a critical operation, ensure it is included in the operational risk register, has been stress-tested, and has a documented business continuity plan.

#### Discrimination Law

AI systems that make decisions about individuals on the basis of protected attributes may breach Australian anti-discrimination law, even if the discrimination is indirect (proxy discrimination). Protected attributes include:

- Sex, gender identity, sexual orientation (SDA)
- Disability (DDA)
- Age (ADA)
- Race, colour, national or ethnic origin (RDA)

**Action:** For each AI system that makes decisions about individuals, conduct a bias audit. Assess whether the system uses proxy variables that correlate with protected attributes (e.g. postcode as proxy for race, time in workforce as proxy for age). Document the results.

#### Australian Consumer Law — Section 18

AI-generated content, claims, or representations that are misleading or deceptive may breach ACL s 18. This applies to:

- AI-generated marketing copy that makes false claims.
- Chatbot responses that provide inaccurate information about products or services.
- AI pricing algorithms that misrepresent prices.
- AI-generated images or videos that misrepresent products.

**Action:** For each AI system that generates consumer-facing content, ensure there is a human review process and that claims can be substantiated.

#### Sector-Specific Rules

- **NSW Government:** NSW AI Assurance Framework applies to all NSW Government agencies. Requires mandatory AI impact assessment, risk classification, and assurance review before deployment.
- **Financial services (ASIC):** Robo-advice tools must comply with the *Corporations Act 2001* requirements for personal advice, including the best interests duty. ASIC Regulatory Guide 255 provides guidance on digital advice.
- **Health (TGA):** AI-based software that makes clinical decisions or diagnoses may be regulated as a medical device under the *Therapeutic Goods Act 1989*.
- **Health (AHPRA):** Registered health practitioners using AI must comply with professional obligations, including informed consent and duty of care.

### Step 4: Vendor AI Due Diligence

For third-party AI tools, the inventory should capture:

- **Vendor name and jurisdiction** — Where is the vendor located? Where is data processed?
- **Model cards** — Does the vendor provide a model card or equivalent documentation describing the model's intended use, limitations, training data, and bias testing results?
- **Data handling** — Where is customer data stored and processed? Is data used to train or improve the vendor's models? Is this disclosed?
- **Terms of service** — Who owns the inputs? Who owns the outputs? Does the vendor claim a licence over prompts or generated content?
- **Liability** — Does the vendor accept liability for AI errors? Most vendor terms exclude liability for AI outputs. Flag this as a risk.
- **Privacy compliance** — Has the vendor been assessed for compliance with Australian Privacy Principles? Cross-border disclosure (APP 8) may apply if data is processed offshore.
- **Security** — What security measures does the vendor implement? Model inversion attacks, prompt injection, and data leakage are known risks.
- **Exit strategy** — Can the organisation extract its data? If the model has been fine-tuned on the organisation's data, can the weights be recovered?

### Step 5: Governance and Accountability

The inventory should identify:

- **Risk owner** — Who owns the risk for each AI system? This should be a named individual with appropriate seniority.
- **Approval authority** — Who approved the deployment of each AI system? Was the approval documented?
- **Review cadence** — How often is each AI system reviewed? Annual? Quarterly? Continuous monitoring?
- **Incident response** — Is there a documented process for AI incidents (biased decisions, data leakage, model failure)?

### Step 6: Training and Awareness

The inventory should note:

- Whether staff who use or oversee AI systems have received training on AI risks and limitations.
- Whether decision-makers who rely on AI outputs understand the system's error rates and limitations.
- Whether there is a process for raising concerns about AI systems (whistleblower protections).

### Step 7: Sunsetting and Decommissioning

The inventory should record:

- **Expected lifespan** — When is the AI system expected to be retired or replaced?
- **Decommissioning plan** — What happens to the data when the system is retired? Are there data retention obligations?
- **Sunset triggers** — What conditions would trigger early retirement? (e.g. regulatory change, accuracy degradation, bias findings)

## Output Format

The AI Inventory should be produced as a structured document (spreadsheet, database, or governance platform) with the following minimum columns:

| Field | Description |
|-------|-------------|
| System ID | Unique identifier |
| System Name | Human-readable name |
| Vendor/Developer | Internal team or external vendor |
| Deployment Date | Date first put into use |
| Business Owner | Named individual |
| Purpose | Intended purpose and actual use cases |
| Decisions About Individuals? | Yes/No |
| Decision Significance | Low/Medium/High |
| Personal Information Processed? | Yes/No |
| Human Oversight | In-loop / On-loop / None |
| Privacy Policy Disclosed? | Yes/No |
| Bias Audit Conducted? | Yes/No |
| APRA CPS 230 Critical? | Yes/No/N/A |
| Consumer-Facing? | Yes/No |
| ACL Risk | Low/Medium/High |
| Sector-Specific Rules | List applicable frameworks |
| Vendor Jurisdiction | Country |
| Data Processed Offshore? | Yes/No |
| Model Card Available? | Yes/No |
| Vendor Liability for Errors? | Yes/No |
| Risk Owner | Named individual |
| Review Cadence | Frequency |
| Next Review Date | Date |
| Sunset Date | Date or ongoing |

## Australian Spelling and Terminology Notes

- Use "organisation" (not "organization")
- Use "authorised" (not "authorized")
- Use "licence" (noun) and "license" (verb)
- Use "programme" is less common in Australian English; prefer "program" unless in formal legal contexts
- Use "judgment" (not "judgement") in legal contexts
- Statutory references: "Privacy Act 1988 (Cth)", "Competition and Consumer Act 2010 (Cth)"

## Key AustLII and Regulator Links

- Privacy Act 1988: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/pa1988108/
- OAIC AI Guidance: https://www.oaic.gov.au/consumer/data-responsibilities/artificial-intelligence
- Competition and Consumer Act 2010: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/caca2010265/
- APRA CPS 230: https://www.apra.gov.au/operational-risk-management
- AU AI Ethics Framework: https://www.industry.gov.au/publications/australias-artificial-intelligence-ethics-framework
- NSW AI Assurance Framework: https://www.digital.nsw.gov.au/policy/artificial-intelligence
- DITRDCA AI Guardrails Consultation: https://consult.industry.gov.au/supporting-responsible-ai
