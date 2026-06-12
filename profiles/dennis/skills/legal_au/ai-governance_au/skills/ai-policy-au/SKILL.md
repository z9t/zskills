---
name: ai-policy-au
description: Human-facing AI use policy template for Australian organisations. Covers scope, approved tools register, prohibited uses, data handling, human oversight requirements, transparency obligations under the Privacy Act 1988 and OAIC guidance, accountability, intellectual property considerations, review cadence, and breach response.
category: ai-governance
jurisdiction: au
version: "1.0"
last_updated: "2026-05-22"
author: Vibelaw
load_reference: none
future_reference: AI_GOVERNANCE.md (to be built — will provide consolidated overview of Australian AI regulatory framework)
---

# AI Use Policy (Australia)

## Purpose

This skill provides a template and drafting guide for an organisational AI use policy tailored to Australian legal requirements. Unlike technical or agent-facing skills, this is a human-facing policy document intended to be adopted, customised, and communicated to staff, contractors, and other personnel within an Australian organisation. It sets the boundaries for acceptable AI use, establishes governance structures, and ensures compliance with the *Privacy Act 1988* (Cth), the *Australian Consumer Law*, anti-discrimination legislation, and sector-specific obligations.

## Disclaimer

This skill provides a template and general guidance only. It does not constitute legal advice. Every organisation's AI risk profile is different. The policy should be adapted to the organisation's size, sector, AI maturity, and regulatory exposure. The DITRDCA mandatory guardrails consultation (2024) indicates forthcoming legislative change. Organisations should seek independent legal advice before adopting this policy. This skill does not create a solicitor-client relationship.

## Framework

### Why an AI Use Policy Is Necessary

Under Australian law, an organisation that uses AI systems without a documented policy governing their use faces several legal risks:

1. **Privacy Act 1988 — APP 1.2:** An APP entity must have a clearly expressed and up-to-date privacy policy about how it manages personal information. The OAIC requires disclosure of automated decision-making. Without an AI use policy, the organisation may fail to meet its transparency obligations.

2. **Directors' duties — Corporations Act 2001 s 180:** Directors must exercise their powers with due care and diligence. Failing to govern AI use may breach this duty. A documented, board-approved AI policy is evidence of due care.

3. **Australian Consumer Law — ACL s 18:** Without clear guidance, staff may use AI to generate misleading content, exposing the organisation to liability.

4. **Anti-discrimination law:** Without clear prohibitions on high-risk AI uses (e.g. automated hiring decisions without bias testing), the organisation may face discrimination claims.

5. **APRA CPS 230:** For financial services entities, an AI use policy is part of the operational risk management framework.

### Load Reference

None. A consolidated AI_GOVERNANCE.md reference has not yet been built. When available, it will provide a unified overview of the Australian AI regulatory framework with links to primary sources on AustLII and regulator websites.

## Policy Template

The following is a comprehensive AI use policy template. Organisations should adapt it to their specific circumstances, adding, removing, or modifying provisions as needed. Text in [square brackets] should be customised.

---

# [Organisation Name] AI Use Policy

**Version:** [1.0]
**Date:** [DD Month YYYY]
**Approved by:** [Board / Executive / CEO]
**Review date:** [DD Month YYYY + 12 months]
**Policy owner:** [Name and title]

---

## 1. Purpose

This policy sets out the principles and rules governing the use of artificial intelligence (AI) tools and automated decision-making systems by [Organisation Name] personnel. It is designed to:

- Ensure compliance with the *Privacy Act 1988* (Cth), the *Australian Consumer Law*, anti-discrimination legislation, and other applicable laws.
- Protect the privacy of personal information and the confidentiality of [Organisation Name]'s information.
- Maintain the trust of our clients, customers, employees, and the public.
- Promote the responsible and ethical use of AI consistent with Australia's AI Ethics Framework.

## 2. Scope

### 2.1 Who Is Covered

This policy applies to all:

- Employees (permanent, fixed-term, casual)
- Contractors and consultants
- Volunteers and interns
- Board members
- Any other person who uses [Organisation Name]'s systems or data

### 2.2 What Is Covered

This policy applies to all AI tools and automated decision-making systems, including but not limited to:

- **Generative AI** — Large language models (e.g. ChatGPT, Microsoft Copilot, Google Gemini, Claude), image generators, code generators.
- **Predictive AI** — Machine learning models used for scoring, classification, prediction, or recommendation.
- **Automated decision-making** — Any system that makes decisions about individuals without meaningful human intervention.
- **Embedded AI** — AI features integrated into enterprise software (e.g. CRM, HR, finance platforms).
- **Internally developed AI** — Models, algorithms, or systems built by [Organisation Name]'s data or engineering teams.

### 2.3 What Is Not Covered

This policy does not apply to:

- Personal use of AI tools on personal devices for non-work purposes (though staff should not access [Organisation Name] data from personal devices for AI use).
- Traditional software that does not involve machine learning, generative capabilities, or automated decision-making about individuals.

## 3. Definitions

- **AI Tool:** Any software, platform, or service that uses machine learning, natural language processing, computer vision, or other AI techniques to generate content, make predictions, classify data, or automate decisions.
- **Approved AI Tool:** An AI tool that has been assessed and approved for use in accordance with this policy and is listed on the Approved AI Register.
- **Automated Decision-Making (ADM):** A decision made about an individual without meaningful human intervention, including decisions made by rules-based systems and machine learning models.
- **High-Risk AI Use:** Use of AI that involves decisions with a legal or similarly significant effect on individuals, or that poses a material risk of harm.
- **Personal Information:** Has the meaning given in the *Privacy Act 1988* (Cth) — information or an opinion about an identified individual, or an individual who is reasonably identifiable.
- **Business Information:** Non-public information about [Organisation Name]'s operations, including financial data, strategic plans, commercial agreements, and intellectual property.
- **Customer Data:** Any data provided by or relating to [Organisation Name]'s clients or customers.

## 4. Approved AI Tools

### 4.1 Approved AI Register

[Organisation Name] maintains an Approved AI Register listing all AI tools that have been assessed and approved for use. Staff may only use AI tools listed on the Register for work purposes.

The Register shall include for each tool:

- Tool name and vendor
- Approved use cases
- Prohibited use cases
- Data classification permitted (public / internal / confidential / restricted)
- Human oversight requirements
- Approval date and approving authority

### 4.2 Requesting Approval for a New AI Tool

Staff who wish to use an AI tool not on the Approved AI Register must submit a request to [the AI Governance Committee / Privacy Officer / IT Security]. The request must include:

- The tool name and vendor
- The proposed use case
- The data types to be used with the tool
- Whether the tool will be used to make or inform decisions about individuals

The request will be assessed against this policy and, if approved, the tool will be added to the Approved AI Register.

### 4.3 Prohibition on Shadow AI

Staff must not use AI tools for work purposes that are not listed on the Approved AI Register. This includes free or trial versions of AI tools, browser extensions with AI functionality, and AI features embedded in non-approved software.

Use of unapproved AI tools is a breach of this policy and may result in disciplinary action.

## 5. Prohibited AI Uses

The following uses of AI are prohibited under all circumstances:

### 5.1 High-Risk Decisions Without Human Oversight

AI must not be used to make decisions about individuals that have a legal or similarly significant effect without meaningful human oversight. This includes:

- Decisions about hiring, promotion, performance management, or termination of employment.
- Decisions about credit, lending, or insurance eligibility or terms.
- Decisions about access to essential services (housing, healthcare, education, social security).
- Decisions with legal consequences (immigration, criminal justice, regulatory enforcement).

For these high-risk decisions, a human decision-maker must review and take responsibility for the final decision. The AI output may be used only as a decision support tool, not as the primary decision-maker.

### 5.2 Decisions Without Transparency or Contestability

AI must not be used to make decisions about individuals unless:

- The individual is informed that AI was used in the decision-making process.
- The individual is given a meaningful explanation of how the decision was reached.
- The individual has a clear and accessible pathway to challenge the decision and seek human review.

### 5.3 Misleading or Deceptive Content

AI must not be used to generate content that is misleading, deceptive, or likely to mislead or deceive. This includes:

- AI-generated marketing claims that cannot be substantiated.
- AI-generated images or videos that misrepresent products, services, or people.
- AI-generated responses to customers that provide inaccurate information about products, services, pricing, or terms.

All AI-generated content intended for external publication must be reviewed and approved by a human before release.

### 5.4 Training on Personal or Confidential Information

Staff must not input the following categories of information into AI tools unless the tool has been specifically approved for that data classification and the vendor has contractually committed not to use the data for model training:

- **Personal Information** — Including but not limited to names, contact details, identification numbers, financial information, health information, and any other information from which an individual is reasonably identifiable.
- **Sensitive Information** — Including but not limited to health information, racial or ethnic origin, political opinions, religious beliefs, sexual orientation, biometric data, and criminal record information.
- **Confidential Business Information** — Including but not limited to trade secrets, financial results before public release, strategic plans, merger and acquisition activity, and commercially sensitive agreements.
- **Legally Privileged Information** — Any communication subject to legal professional privilege. Inputting privileged material into an AI tool may waive privilege.
- **Customer Data** — Any data provided by or relating to clients or customers, unless specifically approved.

### 5.5 Discriminatory or Biased Use

AI must not be used in a manner that directly or indirectly discriminates against individuals on the basis of protected attributes, including sex, gender identity, sexual orientation, disability, age, race, colour, national or ethnic origin, or any other attribute protected by Commonwealth or state anti-discrimination law.

Where AI is used to make or inform decisions about individuals, the organisation must conduct bias testing before deployment and periodically thereafter.

### 5.6 Other Prohibited Uses

- AI must not be used to generate or distribute content that is illegal, harmful, defamatory, or harassing.
- AI must not be used to impersonate individuals without their consent.
- AI must not be used to circumvent security controls, including generating malicious code, crafting phishing emails, or bypassing access controls.
- AI must not be used in a manner that breaches any professional obligations, including legal, medical, accounting, or financial services obligations.

## 6. Data Handling Requirements

### 6.1 Data Classification

[Organisation Name] classifies data into four tiers. AI tools may only be used with data matching their approved classification level:

- **Public** — Information approved for public release. May be used with any AI tool.
- **Internal** — Information for internal use within [Organisation Name]. May be used with approved AI tools where the vendor does not use data for training.
- **Confidential** — Information whose unauthorised disclosure could harm [Organisation Name] or its stakeholders. May only be used with approved AI tools where data is encrypted, training is disabled, and the vendor has contractual confidentiality obligations.
- **Restricted** — Highly sensitive information (e.g. health records, financial account data, legally privileged material). Must not be input into any AI tool unless specifically approved by [Legal / Privacy Officer / CISO] on a case-by-case basis.

### 6.2 Data Minimisation

Staff must apply the principle of data minimisation when using AI tools. Only the minimum amount of data necessary for the task should be used. Where possible, data should be de-identified or aggregated before input.

### 6.3 Vendor Data Handling

Before using an AI tool, staff must verify the vendor's data handling practices through the Approved AI Register. Staff must not assume that a vendor does not use data for training. The default assumption is that all AI tool vendors may use inputs for model training unless the Approved AI Register confirms otherwise.

### 6.4 Offshore Data Processing

If an AI tool processes data offshore, staff must verify that this has been assessed and approved as part of the vendor review process. APP 8 of the *Privacy Act 1988* imposes obligations on cross-border disclosure of personal information.

## 7. Human Oversight Requirements

### 7.1 Oversight Levels

The following human oversight levels apply to all AI use:

- **Human in the Loop (High-Risk):** A human decision-maker must review the AI output and exercise independent judgment before a decision is made. The human decision-maker must have sufficient information, time, and training to meaningfully evaluate the AI output. Required for: decisions with legal or similarly significant effects on individuals; AI-generated content for external publication; AI-generated legal, medical, or financial advice.

- **Human on the Loop (Medium-Risk):** A human monitors the AI system's operation and can intervene if anomalies are detected. The human need not review every output, but must have the capability to override and the system must alert the human to potential issues. Required for: automated customer service routing; content recommendation; fraud detection flagging; predictive analytics for business operations.

- **Documented (Low-Risk):** The AI use is documented, and the system's limitations are understood, but real-time human oversight is not required. Required for: internal productivity tools (e.g. document summarisation, code generation with human review); data analysis with human interpretation.

### 7.2 Meaningful Oversight

Human oversight must be meaningful, not cosmetic. This requires:

- The human must have the authority and ability to override the AI decision or output.
- The human must have sufficient training to understand the AI system's limitations, error rates, and known biases.
- The human must have sufficient time to consider the AI output — automated workflows that pressure humans to approve AI decisions without consideration are prohibited.
- The human must document their review where the decision has legal or similarly significant effect.

## 8. Transparency Obligations

### 8.1 Notification to Affected Individuals

Where AI is used to make or inform a decision about an individual, [Organisation Name] must:

- Inform the individual that AI was used in the decision-making process.
- Provide a plain-language explanation of how the AI system works and what factors it considers.
- Inform the individual of their right to request human review of the decision.
- Provide contact details for the individual to exercise their rights.

### 8.2 Privacy Policy Disclosure

[Organisation Name]'s Privacy Policy must disclose:

- The types of automated decision-making used by the organisation.
- The kinds of personal information used in automated decision-making.
- How individuals can obtain information about automated decisions made about them.
- How individuals can challenge automated decisions.

This is required by APP 1.2 and the OAIC's AI guidance.

### 8.3 Customer-Facing AI

Where AI is used in customer-facing interactions (e.g. chatbots, virtual assistants), [Organisation Name] must:

- Clearly disclose that the customer is interacting with an AI system, not a human.
- Provide a mechanism for the customer to escalate to a human.
- Not misrepresent the AI as a human.

## 9. Accountability and Governance

### 9.1 Roles and Responsibilities

- **[Board / Executive]:** Approves this policy. Ensures AI governance is integrated into the organisation's risk management framework.
- **[AI Governance Officer / Committee]:** Maintains the Approved AI Register. Assesses new AI tool requests. Monitors regulatory developments. Reports to [Board / Executive] on AI risks.
- **[Privacy Officer]:** Ensures AI use complies with the *Privacy Act 1988*. Conducts Privacy Impact Assessments for high-risk AI deployments.
- **[IT Security / CISO]:** Assesses security of AI tools. Monitors for shadow AI use. Manages AI-related security incidents.
- **[Legal]:** Advises on legal risks. Reviews vendor terms of service for AI procurement.
- **[Managers]:** Ensure their teams comply with this policy. Report suspected breaches.
- **[All Staff]:** Comply with this policy. Report concerns. Do not use unapproved AI tools.

### 9.2 Training and Awareness

All staff must complete AI use training upon commencement and annually thereafter. The training must cover:

- This policy and its requirements.
- Approved and prohibited uses of AI.
- Data handling rules when using AI.
- Privacy and confidentiality obligations.
- How to identify and report AI-related concerns.

Records of training completion must be maintained.

### 9.3 Breach Reporting

Any actual or suspected breach of this policy must be reported immediately to [AI Governance Officer / Manager / Privacy Officer]. Reports may be made confidentially. [Organisation Name] will not tolerate retaliation against individuals who report concerns in good faith.

Suspected breaches will be investigated promptly. Confirmed breaches may result in disciplinary action, up to and including termination of employment or engagement.

### 9.4 Regular Audits

[Organisation Name] will conduct regular audits of AI use, including:

- Quarterly review of the Approved AI Register for accuracy and completeness.
- Annual audit of actual AI tool usage (including shadow AI detection).
- Biannual review of AI-related incidents and complaints.
- Annual review of AI risk register.

## 10. Intellectual Property

### 10.1 Ownership of AI Outputs

Under Australian law, the copyright status of AI-generated works is unresolved. Copyright requires human authorship, and purely AI-generated works may not be protected.

The ownership of AI-generated outputs also depends on the terms of service of the AI tool used:

- Some vendors assign ownership of outputs to the user.
- Some vendors claim ownership or a licence over outputs.
- Some vendors disclaim any IP interest but note that AI-generated content may not be protectable.

Staff must not assume that [Organisation Name] owns AI-generated outputs. The Approved AI Register specifies the IP position for each tool.

### 10.2 Third-Party IP Infringement

AI tools may generate content that reproduces or closely resembles third-party copyright material. [Organisation Name] may face copyright infringement claims if it uses such outputs.

Staff must exercise caution when using AI-generated content in external-facing materials. Where possible, AI-generated content should be verified for originality using plagiarism detection tools.

### 10.3 Commercial Confidentiality

Staff must not input [Organisation Name]'s trade secrets, patentable inventions, or commercially sensitive information into AI tools unless the tool is approved for confidential data and the vendor does not use data for training.

## 11. Review and Update

This policy will be reviewed and updated:

- At least annually.
- Upon material changes to AI regulation in Australia (including enactment of DITRDCA guardrails legislation).
- Upon material changes to the organisation's AI use or risk profile.
- Following any significant AI-related incident.

The current version of this policy is maintained by [Policy Owner] and published on [intranet location].

## 12. Breach Response Plan

If an AI-related data breach or incident occurs, the following steps must be taken:

1. **Containment:** Immediately cease use of the affected AI tool. If personal information has been disclosed, take steps to retrieve or secure it.
2. **Assessment:** Within [24 hours], assess whether the breach is an Eligible Data Breach under the Notifiable Data Breaches scheme. Consider whether the breach involves personal information, whether unauthorised access or disclosure has occurred, and whether the breach is likely to result in serious harm.
3. **Notification:** If the breach is an Eligible Data Breach, notify the OAIC and affected individuals as soon as practicable. For APRA-regulated entities, consider notification to APRA.
4. **Investigation:** Investigate the root cause. Document findings and remedial actions.
5. **Review:** Review this policy and the Approved AI Register to prevent recurrence.

## 13. Related Documents

- [Organisation Name] Privacy Policy
- [Organisation Name] Data Classification Policy
- [Organisation Name] IT Acceptable Use Policy
- Approved AI Register
- AI Vendor Due Diligence Framework

## 14. Approval

This policy was approved by [Board / Executive / CEO] on [date].

---

[Signed]

[Name]
[Title]
[Date]

---

## Output Format

When using this skill to draft an AI use policy, the output should be:

1. **Policy document** — The full policy in the template format above, customised for the requesting organisation.
2. **Implementation guidance** — Practical notes on roll-out, training, and communication.
3. **Gap analysis** — Identification of matters not covered by the policy that the organisation should consider addressing (e.g. sector-specific requirements, international operations).
4. **Approved AI Register template** — A structured record for listing approved AI tools with the fields specified in section 4.1.

## Australian Spelling and Terminology Notes

- Use "organisation" (not "organization")
- Use "authorised" (not "authorized")
- Use "licence" (noun) and "license" (verb)
- Use "defence" (not "defense")
- Use "judgment" (not "judgement") in legal contexts
- Statutory references: "Privacy Act 1988 (Cth)", "Competition and Consumer Act 2010 (Cth)"

## Key AustLII and Regulator Links

- Privacy Act 1988: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/pa1988108/
- OAIC AI Guidance: https://www.oaic.gov.au/consumer/data-responsibilities/artificial-intelligence
- Notifiable Data Breaches scheme: https://www.oaic.gov.au/privacy/notifiable-data-breaches
- Australian Consumer Law: https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/caca2010265/
- AU AI Ethics Framework: https://www.industry.gov.au/publications/australias-artificial-intelligence-ethics-framework
- APRA CPS 230: https://www.apra.gov.au/operational-risk-management
