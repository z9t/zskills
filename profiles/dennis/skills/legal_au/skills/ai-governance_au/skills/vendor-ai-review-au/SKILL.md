---
name: vendor-ai-review-au
description: AI vendor due diligence framework for Australian organisations. Covers training data provenance and copyright risk, model cards, data handling and APP 8 cross-border disclosure, terms of service review, liability allocation, security risks, privacy compliance, exit strategy, and regulatory notification obligations.
category: ai-governance
jurisdiction: au
version: "1.0"
last_updated: "2026-05-22"
author: Vibelaw
load_reference: none
future_reference: AI_GOVERNANCE.md (to be built — will provide consolidated overview of Australian AI regulatory framework)
---

# Vendor AI Review (Australia)

## Purpose

This skill provides a structured due diligence framework for Australian organisations procuring or using third-party AI tools, including SaaS platforms, API services, open-source models, and embedded AI features. The framework addresses the unique legal risks posed by AI vendors operating under foreign legal regimes, where customer data may be used for model training, liability is often disclaimed, and Australian privacy law protections may not be understood or honoured by the vendor. It is designed for procurement teams, legal counsel, privacy officers, and IT security professionals.

## Disclaimer

This skill provides general legal information only and does not constitute legal advice. The AI vendor landscape is evolving rapidly, with frequent changes to terms of service, data handling practices, and model capabilities. The DITRDCA mandatory guardrails consultation (2024) may introduce new obligations for AI procurement. Organisations should seek independent legal advice for specific vendor arrangements. This skill does not create a solicitor-client relationship.

## Framework

### The Australian Regulatory Context for AI Procurement

When an Australian organisation procures an AI tool from a third-party vendor, it does not outsource its legal obligations. Under Australian law, the organisation remains responsible for:

1. **Privacy Act 1988 (Cth) compliance** — If personal information is disclosed to a vendor, the organisation remains an APP entity with obligations under the Australian Privacy Principles, including APP 8 (cross-border disclosure), APP 11 (security), and the Notifiable Data Breaches scheme.
2. **Australian Consumer Law (ACL) compliance** — If the vendor's AI generates consumer-facing content, the organisation may be liable for misleading representations under ACL s 18.
3. **Anti-discrimination law compliance** — If a vendor's AI makes or informs decisions about individuals, the organisation may be liable for discriminatory outcomes.
4. **Directors' duties** — Under the *Corporations Act 2001*, directors must exercise due care and diligence in procurement decisions, including the selection of AI vendors.
5. **Sector-specific obligations** — APRA CPS 230 for financial services, TGA requirements for health, NSW AI Assurance Framework for government.

The vendor, particularly if based overseas, may not be subject to Australian law or may not understand its application.

### Load Reference

None. A consolidated AI_GOVERNANCE.md reference has not yet been built. When available, it will provide a unified overview of the Australian AI regulatory framework with links to primary sources on AustLII and regulator websites.

## Due Diligence Protocol

### Step 1: Training Data Assessment

#### 1.1 Training Data Provenance

The most significant legal risk in AI procurement arises from the training data used to build the vendor's model. Australian law is unsettled on several key questions.

**Copyright Risk:** Under the *Copyright Act 1968 (Cth)*, the reproduction of copyright material requires a licence or an applicable exception. The fair dealing exceptions (ss 40-43 for research or study, criticism or review, parody or satire, reporting news, and legal advice) are limited in scope and may not extend to commercial AI training. Whether the ingestion of copyright material for AI training constitutes reproduction is untested in Australian courts. Key questions:

- **What data was the model trained on?** Can the vendor identify the training datasets? If the vendor is opaque about training data, treat this as a red flag.
- **Was the training data lawfully obtained?** Were licences obtained for copyright material? Were website terms of service complied with? Was data scraped from the open web, and if so, did the scraping comply with the *Copyright Act* and the website's terms?
- **Does the model reproduce training data?** Some models have been shown to memorise and reproduce verbatim excerpts from training data. If the model generates content that reproduces third-party copyright material, the organisation using that output may face copyright infringement risk.
- **AU fair dealing uncertainty:** Unlike the US fair use doctrine, Australian fair dealing is a closed list of specific purposes. There is no clear Australian position on whether commercial AI training falls within any fair dealing exception. Organisations should assume that unauthorised use of copyright material for AI training may infringe copyright.

**Action:** Request the vendor to disclose training data sources. If the vendor refuses, document the refusal and assess the risk. Consider contractual indemnities from the vendor for copyright infringement claims, but note that most vendors will not provide these.

#### 1.2 Privacy Risk in Training Data

If the training data includes personal information (as defined by the Privacy Act 1988), additional questions arise:

- **Was the personal information collected with consent?** The OAIC has indicated that scraping personal information from public websites for AI training may not comply with the Privacy Act.
- **Was sensitive information used?** APP 3.3 restricts collection of sensitive information without consent.
- **Can individuals exercise their rights?** Can an individual whose personal information was used in training data access it (APP 12), correct it (APP 13), or request its deletion? In practice, deleting specific data points from a trained model is technically challenging and often impossible.

**Action:** Request the vendor to confirm whether personal information was used in training data and whether consent was obtained. If personal information from Australian individuals was used without consent, this may engage the Notifiable Data Breaches scheme if the organisation becomes aware of it.

### Step 2: Model Card and Documentation Review

#### 2.1 Does the Vendor Provide a Model Card?

A model card (or equivalent documentation such as a system card, transparency note, or AI factsheet) is a structured document that describes:

- **Intended use** — What the model is designed for and, critically, what it is not designed for.
- **Limitations** — Known failure modes, edge cases, conditions where the model is unreliable.
- **Training data** — Description of training datasets, including composition and known biases.
- **Bias testing results** — Performance across demographic groups, fairness metrics.
- **Evaluation results** — Accuracy, precision, recall, and other relevant metrics.

**Action:** If the vendor does not provide a model card, ask why. The absence of a model card is a red flag indicating that the vendor may not have conducted adequate testing or may be unwilling to disclose limitations.

#### 2.2 Review the Model Card

If a model card is provided, review it critically:

- **Does the intended use match the organisation's intended use?** Using a model outside its intended use increases risk.
- **Are the limitations relevant to the organisation's context?** For example, a model that performs poorly on non-English text may be unsuitable for an organisation serving multilingual communities.
- **Has bias testing been conducted on demographic groups relevant to Australia?** US-centric bias testing may not capture biases relevant to Australian populations, particularly Aboriginal and Torres Strait Islander peoples.
- **Are the evaluation results sufficient?** Consider whether independent benchmarking or additional testing is needed.

### Step 3: Data Handling Assessment

#### 3.1 Where Is Customer Data Processed?

Under APP 8, an APP entity that discloses personal information to an overseas recipient must take reasonable steps to ensure the recipient does not breach the Australian Privacy Principles. Alternatively, the entity remains accountable for the recipient's acts and practices.

- **Data location:** Where are the vendor's servers? Australia? United States? EU? Multiple jurisdictions? If data is processed offshore, APP 8 applies.
- **Sub-processors:** Does the vendor use sub-processors? Where are they located? Are sub-processors disclosed?
- **Data residency:** Can the organisation require data to be stored and processed in Australia? Some vendors offer Australian data residency as a paid option.

**Action:** Map the data flows. If personal information is disclosed offshore, document the APP 8 assessment. Consider whether the vendor's contractual commitments and security certifications are sufficient "reasonable steps."

#### 3.2 Is Customer Data Used to Improve the Model?

Many AI vendors use customer inputs (prompts, uploaded data) to train or improve their models. This is a critical privacy and confidentiality issue.

- **Model training opt-out:** Does the vendor offer an opt-out from training on customer data? Is it clearly documented?
- **Default setting:** Is the training opt-in or opt-out? Many vendors default to using customer data unless the customer actively opts out.
- **Enterprise agreements:** Do enterprise or business-tier agreements include different data handling terms from consumer-tier offerings?
- **Confidential information:** If the organisation inputs confidential business information, legal advice, or commercially sensitive data, and the vendor uses that data for training, the confidentiality may be lost. Australian law on confidentiality protects information imparted in circumstances importing an obligation of confidence, but uploading to a vendor's platform may not meet this test if the terms permit use.

**Action:** Determine whether the vendor uses customer data for training. If so, ensure the organisation's AI use policy prohibits inputting confidential or personal information unless training is disabled. This is particularly important for legally privileged material — inputting privileged communications into a model that trains on them may waive privilege.

#### 3.3 Data Deletion and Retention

- **Can the organisation delete its data from the vendor's systems?** What is the deletion process? How long does deletion take?
- **Can data be deleted from trained models?** If the vendor has already trained on the organisation's data, deletion from a trained model is technically challenging ("machine unlearning"). Most vendors cannot guarantee deletion of data once incorporated into model weights.
- **Right to erasure:** The Privacy Act 1988 does not contain a general right to erasure equivalent to the GDPR's Article 17, but APP 11 requires an entity to destroy or de-identify personal information no longer needed. Reforms proposed by the Attorney-General's Department would introduce a right to erasure.

**Action:** Review the vendor's data deletion policies and assess whether they meet APP 11 obligations.

### Step 4: Terms of Service Review

#### 4.1 Intellectual Property — Who Owns the Inputs and Outputs?

- **Inputs:** Who owns the prompts, uploaded data, and other inputs? Most vendor terms acknowledge customer ownership of inputs, but some claim a broad licence to use inputs for service improvement (including model training). Review the licence grant carefully.
- **Outputs:** Who owns the AI-generated outputs? Vendor positions vary:
  - Some vendors assign ownership of outputs to the customer.
  - Some vendors claim ownership but grant the customer a licence.
  - Some vendors disclaim any IP in outputs, noting that AI-generated content may not be protectable by copyright (an unresolved question under Australian law).
- **Infringement risk:** If the model generates content that infringes third-party IP, who is liable? Most vendors disclaim liability. Some offer IP indemnities for enterprise customers.

**Action:** Review IP terms carefully. The organisation should retain ownership of inputs with a limited licence for service provision (not model training). For outputs, the organisation should receive ownership or a perpetual, irrevocable licence. Flag any terms where the vendor claims a licence over prompts or outputs.

#### 4.2 Liability

Most AI vendors disclaim all liability for AI outputs. This is a critical risk for Australian organisations.

- **Disclaimer of warranty:** Vendors typically provide AI tools "as is" and "as available," disclaiming any warranty of accuracy, fitness for purpose, or non-infringement.
- **Limitation of liability:** Liability is typically capped at fees paid (often 12 months' fees), which may be trivial relative to the harm caused by an AI error.
- **Consequential loss:** Most vendor terms exclude consequential loss (loss of profits, business interruption, reputational damage).
- **ACL interaction:** The ACL implies consumer guarantees that cannot be contracted out for consumer transactions (s 64). However, many AI procurement arrangements are business-to-business, where the ACL's protections are more limited. Section 64A permits limitation of liability for non-consumer transactions if fair and reasonable.

**Action:** Flag the liability gap. The organisation should assess whether the AI tool is used in a context where errors could cause significant harm. If so, consider:
- Contractual negotiation for expanded vendor liability (unlikely to succeed with major vendors).
- Insurance coverage for AI errors.
- Internal controls (human review, accuracy thresholds) to mitigate reliance on vendor outputs.

#### 4.3 Audit Rights

- Does the contract provide audit rights? Can the organisation audit the vendor's compliance with privacy, security, and accuracy commitments?
- For regulated entities (APRA, ASIC), audit rights may be a regulatory expectation.

### Step 5: Security Assessment

#### 5.1 AI-Specific Security Risks

AI systems present unique security risks beyond conventional SaaS:

- **Model inversion attacks:** Adversaries may be able to reconstruct training data by querying the model. If the vendor trained on the organisation's data, model inversion could expose confidential information.
- **Prompt injection:** Maliciously crafted inputs may cause the model to ignore its safety instructions, disclose system prompts, or access data from other users.
- **Data leakage:** Models may memorise and reproduce training data, which could include data from other customers.
- **Membership inference:** Adversaries may be able to determine whether specific data was used in training.

**Action:** Review the vendor's security documentation for AI-specific mitigations. Does the vendor conduct red-teaming? Does it have prompt injection defences? Is data isolation between customers adequately assured?

#### 5.2 General Security

- **Encryption:** Data at rest and in transit.
- **Access controls:** Role-based access, multi-factor authentication.
- **Certifications:** ISO 27001, SOC 2, IRAP (for government).
- **Incident response:** Does the vendor have a documented security incident response process? Will the vendor notify the organisation of security incidents affecting its data?

### Step 6: Privacy Compliance

#### 6.1 Does the Vendor Understand Australian Privacy Law?

Many AI vendors are US-based and design their privacy programs around GDPR and CCPA. Australian privacy law differs in important respects:

- **Small business exemption:** The Privacy Act does not apply to businesses with an annual turnover of $3 million or less, unless they handle health information, provide a health service, trade in personal information, are a credit reporting body, or are a contracted service provider for a Commonwealth contract. Many AI vendors may claim the small business exemption, but Australian customer organisations remain bound.
- **No general right to erasure:** Unlike GDPR, the Privacy Act does not provide a general right to erasure. However, APP 11 requires destruction or de-identification when no longer needed. Proposed reforms would introduce a right to erasure.
- **Employee records exemption:** The Privacy Act does not apply to employee records held by an employer in relation to the employment relationship. However, this exemption does not extend to third-party vendors — an AI vendor processing employee records is subject to the Privacy Act.
- **Tax file numbers:** Special protections apply under the *Privacy (Tax File Number) Rule 2015*.
- **Credit reporting:** The *Privacy Act Part IIIA* imposes specific obligations on credit reporting.

**Action:** Review the vendor's privacy policy and data processing agreement. Does it reference Australian privacy law, or only GDPR/CCPA? Flag any gaps.

#### 6.2 Cross-Border Disclosure (APP 8)

- **Countries involved:** List all countries where data is stored or processed.
- **Reasonable steps:** Have reasonable steps been taken to ensure the overseas recipient complies with the APPs? What steps? Contractual clauses? Security certifications?
- **Accountability:** If reasonable steps are not taken, the Australian entity remains accountable for the overseas recipient's acts and practices that breach the APPs.

#### 6.3 Notifiable Data Breaches

If personal information held by the vendor is subject to a data breach, the Australian organisation may have notification obligations under the Notifiable Data Breaches scheme. Key questions:

- Does the vendor contractually commit to notify the organisation of data breaches within a specified timeframe?
- Does the vendor have a process for identifying whether Australian personal information is affected?
- Will the vendor cooperate with the organisation's breach investigation and notification?

### Step 7: Exit Strategy and Data Portability

#### 7.1 Can You Get Your Data Out?

- **Data export:** In what format can data be exported? Is the export format usable?
- **Data portability:** Can data be migrated to another vendor? Are there proprietary formats or lock-in?
- **Transition period:** Does the contract provide a transition period upon termination during which data can be exported?

#### 7.2 Fine-Tuned Models — Can You Get the Weights?

If the organisation has fine-tuned a vendor's model on its own data:

- **Model weights:** Can the fine-tuned weights be exported? Most vendors do not permit this.
- **Continued access:** If the contract terminates, can the organisation continue to use the fine-tuned model? Typically not if hosted by the vendor.
- **Vendor lock-in:** Fine-tuning creates significant vendor lock-in. Assess this risk before committing to fine-tuning.

### Step 8: Regulatory Notification

If personal information is disclosed to a vendor and the data handling is not in accordance with the Privacy Act, the organisation may have notification obligations to the OAIC. Additionally:

- **APRA-regulated entities** must notify APRA of material outsourcing arrangements involving critical operations.
- **Government agencies** may have obligations under the NSW AI Assurance Framework or other state/territory frameworks.
- **ASX-listed entities** may have continuous disclosure obligations if an AI vendor arrangement poses a material risk.

## Output Format

The Vendor AI Review should be documented in a structured report:

```
VENDOR AI DUE DILIGENCE REPORT

1. VENDOR SUMMARY
   - Vendor name, ACN/ABN, jurisdiction, website
   - AI product name, version, service type (SaaS / API / on-premises)

2. TRAINING DATA
   - Data sources disclosed? [Yes/No/Partial]
   - Copyright risk: [Low/Medium/High]
   - Privacy risk: [Low/Medium/High]
   - Notes: [Findings and recommendations]

3. MODEL CARD
   - Model card provided? [Yes/No]
   - Intended use match: [Yes/No]
   - Limitations relevant: [Yes/No]
   - Bias testing adequate for AU context: [Yes/No]
   - Notes: [Findings and recommendations]

4. DATA HANDLING
   - Storage locations: [list countries]
   - Processing locations: [list countries]
   - Customer data used for training? [Yes/No/Opt-out available]
   - Sub-processors disclosed? [Yes/No]
   - Deletion capability: [Full/Partial/None]
   - APP 8 assessment: [Compliant/Partially compliant/Non-compliant]

5. TERMS OF SERVICE
   - IP ownership — Inputs: [Customer/Vendor/Shared]
   - IP ownership — Outputs: [Customer/Vendor/Shared]
   - Training licence over inputs: [Yes/No]
   - Liability for AI errors: [Accepted/Limited/Disclaimed]
   - Liability cap: [amount or description]
   - ACL risk: [Low/Medium/High]
   - Audit rights: [Yes/No/Limited]

6. SECURITY
   - AI-specific security: [Prompt injection defences / Red-teaming / Data isolation]
   - Certifications: [ISO 27001 / SOC 2 / IRAP / Other]
   - Incident response notification: [timeframe]

7. PRIVACY
   - Australian privacy law addressed? [Yes/No]
   - APP 8 assessment: [Compliant/Partially compliant/Non-compliant]
   - Notifiable Data Breaches process: [Adequate/Inadequate]

8. EXIT STRATEGY
   - Data export format: [description]
   - Model weights exportable: [Yes/No]
   - Transition period: [timeline]
   - Vendor lock-in risk: [Low/Medium/High]

9. OVERALL RISK RATING: [Low/Medium/High]
   - Recommendation: [Proceed / Proceed with conditions / Do not proceed]
   - Conditions: [list required mitigations]

10. REVIEW
    - Prepared by: [name, date]
    - Reviewed by: [name, date]
```

## Australian Spelling and Terminology Notes

- Use "organisation" (not "organization")
- Use "authorised" (not "authorized")
- Use "licence" (noun) and "license" (verb)
- Use "defence" (not "defense")
- Statutory references: "Privacy Act 1988 (Cth)", "Copyright Act 1968 (Cth)"

## Key AustLII and Regulator Links

- Privacy Act 1988: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/pa1988108/
- Copyright Act 1968: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/ca1968133/
- OAIC AI Guidance: https://www.oaic.gov.au/consumer/data-responsibilities/artificial-intelligence
- Australian Consumer Law (ACL) — Competition and Consumer Act 2010 Schedule 2: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/caca2010265/
- Notifiable Data Breaches scheme: https://www.oaic.gov.au/privacy/notifiable-data-breaches
- APRA CPS 230: https://www.apra.gov.au/operational-risk-management
