---
name: proposal-review-au
description: >
  Australian RFP and tender review — GREEN / YELLOW / RED triage for
  requests for proposal, requests for tender, expressions of interest,
  and other competitive procurement processes under Australian law.
  Covers probity (Commonwealth Procurement Rules and state equivalents),
  ACCC cartel conduct risk (Part IV CCA — collaborative bidding),
  competitive neutrality, evaluation criteria and disappointed tenderer
  standing (Hughes Aircraft Systems v Airservices Australia 1997),
  conditions of tender, IP in proposals (no work-for-hire), ACL s18
  (misleading claims), GST treatment, local content requirements
  (Australian Industry Participation plans), modern slavery reporting,
  insurance requirements, and indemnities interacting with proportionate
  liability. Use when someone says "RFP review", "tender review",
  "proposal review", "bid review", "check this RFP", "government tender",
  "procurement review", or "should we respond to this".
argument-hint: "[paste or attach RFP / tender documents]"
---

# Proposal / RFP / Tender Review (Australia)

## Purpose

Responding to an Australian RFP or tender is not just a commercial exercise
— it is a legal one. A non-compliant bid is dead on arrival. Collaborative
bidding with a competitor can breach the cartel provisions of the Competition
and Consumer Act 2010 (Cth) and attract criminal penalties. Claims in a
proposal about capability or experience that turn out to be untrue can
breach ACL s18. A proposal that submits valuable IP without protecting
confidentiality or ownership can hand the procuring entity an unearned
advantage.

This skill reviews RFPs, tenders, and EOI documents against Australian legal
requirements — both the rules that bind the procuring entity and the rules
that bind the respondent. It triages issues into GREEN (safe to proceed to
bid), YELLOW (specific issues to manage or escalate), and RED (stop — do not
bid without legal advice).

**Australian context applies throughout.** Public sector procurement is
governed by the Commonwealth Procurement Rules (or state equivalents),
which impose probity obligations on government entities. The Competition
and Consumer Act 2010 (Cth) Part IV criminalises bid rigging and cartel
conduct with jail terms for individuals. There is no work-for-hire
doctrine in Australia — IP in a proposal remains with the respondent
unless assigned. ACL s18 imposes strict liability for misleading conduct,
including in tender responses.

## Load the Reference

Before reviewing anything, read:

1. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act,
   ACL, contract law, PPSR, key cases, foreign investment
2. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL specifics,
   unfair terms, consumer guarantees where relevant
3. The practice profile at `~/.claude/plugins/config/legal_au/commercial/CLAUDE.md`
   → `## Playbook` → `Proposal review positions`

If the practice profile doesn't exist yet, say:

> I need your team's proposal review playbook before I can triage. Run the
> cold-start interview to set it up, or tell me your default positions on:
> - Tender response thresholds — at what dollar value or risk level does
>   every tender get solicitor review
> - Preferred governing law and jurisdiction for bid terms and conditions
> - IP protection strategy for proposals (mark as confidential-in-confidence,
>   watermark, or rely on contractual undertakings)
> - Insurance coverage limits the business can meet (public liability,
>   professional indemnity, workers compensation)
> - ACCC cartel conduct safe harbour — do you have a competition law
>   compliance program and clearance process for collaborative bids
> - Any "never bid" criteria (e.g., open-ended indemnities, uncapped
>   liability, mandatory IP assignment in the tender conditions)
>
> I'll record them and apply them consistently from then on.

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister.
> This review identifies commercial risks and potential legal issues under
> Australian law arising from tender and RFP documents. It does not replace
> solicitor review for material procurements. All proposals involving
> significant value, critical obligations, government procurement, or unusual
> risk should be reviewed by a qualified Australian solicitor. I cannot be
> held liable for any loss or damage arising from reliance on this review.

## The Review Framework

Review the tender documents in two passes:

**Pass 1 — Bid/No-Bid Gate:** Is this tender worth responding to? Are there
structural, legal, or commercial barriers that make a response non-viable?
Focus on mandatory conditions, evaluation criteria, indemnities, IP terms,
and insurance requirements.

**Pass 2 — Bid Response Risk:** Assuming the business will respond, what
risks must be managed in preparing and submitting the bid? Focus on ACL
s18 risk in the response, cartel conduct risk in consortium arrangements,
IP protection for proposal content, and compliance with conditions of tender.

## The Triage

Classify the tender into three buckets:

### GREEN — Safe to Proceed to Bid

The tender documents present no material legal risk. Conditions of tender are
standard and can be met. Evaluation criteria are disclosed and fair. IP
treatment is acceptable. Insurance requirements are within the business's
existing coverage. No cartel conduct risk is triggered. The business can
proceed to prepare a response without solicitor review — subject to the
playbook thresholds.

**GREEN requires a configured playbook.** Do not issue GREEN against defaults.
YELLOW is the right call when positions are missing.

**Output:**

```markdown
## Tender Review: [Procuring Entity / Tender Title]

GREEN — safe to proceed to bid

### Executive Summary
The tender documents present no material legal risks under the playbook or
Australian law. Proceed to prepare a response.

| Check | Status | Notes |
|---|---|---|
| Procuring entity | [Commonwealth / State / Local / Private] | |
| Tender type | [RFT / RFP / EOI / RFO] | |
| Conditions of tender | Compliant | [key requirements noted] |
| Evaluation criteria | Disclosed | [weightings if provided] |
| IP treatment | Acceptable | [ownership / licence position] |
| Insurance requirements | Within coverage | [$X PL, $Y PI] |
| Indemnities | Standard | [scope] |
| GST | Addressed | [GST-inclusive / exclusive] |
| Modern slavery | [Applicable / N/A] | [reporting threshold] |
| Cartel conduct risk | None apparent | No consortium / joint bid concern |

**Next step:** Prepare response. No solicitor review required at this stage.
```

### YELLOW — Specific Issues to Manage

One or more issues are flagged that need attention — either before bidding
or as part of managing the bid response. These are not categorical
deal-breakers but require considered action.

**Output:**

```markdown
## Tender Review: [Procuring Entity / Tender Title]

YELLOW — solicitor review recommended on flagged items

### Items for Review

**1. [Issue]** — [section / clause reference]
   What: [one line summary]
   Why flagged: [playbook deviation / statutory risk / commercial concern]
   **Risk:** [🔴/🟠/🟡/🟢]  **Biz impact:** [details]
   Suggested action: [seek legal advice / negotiate / seek clarification /
   proceed with caution]

### Items That Pass

| Check | Status |
|---|---|
| [checks that passed] | ✓ |

**Next step:** Discuss flagged items with [GC / solicitor] before committing
resources to bid preparation.
```

### RED — Stop, Do Not Bid Without Legal Advice

The tender contains a "never bid" position, creates unacceptable legal
exposure, or has conditions that cannot be met without unacceptable risk.
This does not necessarily mean "do not bid" — it means "do not bid until
a solicitor has assessed and advised."

**Output:**

```markdown
## Tender Review: [Procuring Entity / Tender Title]

RED — do not bid without legal advice

### Critical Issues

**1. [Issue]** — [section / clause reference]
   > "[exact quote from tender document]"
   Why this is a problem: [specific risk; cite playbook position or statutory
   provision]
   **Risk:** 🔴  **Biz impact:** [details]
   Recommended response: [seek advice / seek clarification from procuring
   entity / consider whether to bid at all]

**Next step:** Escalate to [GC / named solicitor]. Do not commit bid
resources until legal advice is obtained.
```

## Australian-Specific Checks

These checks fire on every tender review. They are jurisdiction-specific.

### Probity — Public Sector Procurement Rules

Public sector procurement in Australia is governed by a framework of
probity obligations designed to ensure fairness, transparency, and value
for money.

**Commonwealth Procurement Rules (CPRs):**

The CPRs are issued under the Public Governance, Performance and
Accountability Act 2013 (Cth) and apply to all non-corporate Commonwealth
entities and prescribed corporate Commonwealth entities. Key principles:

- **Value for money** is the core rule (CPR 4.4). It is not just lowest
  price — it includes fitness for purpose, whole-of-life costs,
  sustainability, and supplier capability.
- **Open competition** is the default. Direct sourcing is only permitted
  in limited circumstances (CPRs 9.6–9.10).
- **Transparency:** Tender documentation must be publicly available on
  AusTender for procurements above $10,000. Contracts above $10,000 must
  be reported on AusTender within 42 days.
- **Ethical behaviour:** Procuring officials must identify and manage
  conflicts of interest and must not accept gifts or hospitality.
- **Procurement-connected policies** may apply — including the Workplace
  Gender Equality Procurement Principles, the Indigenous Procurement
  Policy, and the Australian Industry Participation policy.

**State and Territory equivalents:**

| Jurisdiction | Key Framework |
|---|---|
| NSW | NSW Procurement Board Directions, Government Procurement (Judicial Review) Act 2018 |
| VIC | Victorian Government Purchasing Board policies, Ministerial Directions for Public Construction Procurement |
| QLD | Queensland Procurement Policy, State Procurement Policy |
| WA | WA Procurement Rules, Department of Finance |
| SA | SA Procurement Framework, State Procurement Board |
| TAS | Treasurer's Instructions, Procurement Framework |
| ACT | Government Procurement Act 2001, Government Procurement Regulation 2007 |
| NT | NT Procurement Framework, Procurement Directions |

**Triaging probity risk:** For public sector procurements, check that the
tender documents are consistent with the applicable procurement framework.
Flag YELLOW if the evaluation criteria appear unclear, inconsistent, or
designed to favour an incumbent. Flag YELLOW if the procurement is a
direct source or limited tender without apparent justification — the
process may be open to challenge by another bidder, affecting the
stability of any contract awarded.

**Key resource — AusTender:** https://www.tenders.gov.au

### ACCC Cartel Conduct Risk — Part IV CCA

**This is the single most dangerous risk area in Australian tender
responses.** Part IV of the Competition and Consumer Act 2010 (Cth)
prohibits cartel conduct, including bid rigging. Penalties include:

- For corporations: the greater of $50 million, three times the benefit
  obtained, or 30% of annual turnover (if benefit cannot be determined).
- For individuals: up to 10 years imprisonment and fines of up to $2.5 million.

**What constitutes cartel conduct in tendering:**

A cartel provision in a contract, arrangement, or understanding between
competitors that has the purpose or effect of:

- **Price fixing:** agreeing on the price to be bid
- **Market sharing:** agreeing not to bid for particular tenders, or
  allocating customers or territories
- **Bid rigging:** agreeing who will win a tender, or submitting cover
  bids (bids that are intentionally non-competitive to create the
  appearance of competition)
- **Restricting output:** limiting the supply of goods or services

**Collaborative bidding — consortium and joint venture risk:**

Submitting a joint bid or consortium bid with a competitor is not
automatically a cartel. But it can be if:

- The parties could realistically have bid independently (so the
  collaboration is not genuinely necessary)
- The collaboration extends beyond what is reasonably necessary for
  the joint bid (e.g., sharing commercially sensitive information
  outside the scope of the bid)
- The arrangement has the effect of substantially lessening
  competition (s45 CCA)

**Safe harbour — joint venture defence (s45AO):**

A cartel provision may be permitted if it is for the purposes of a
joint venture and is reasonably necessary for undertaking the joint
venture. But this is a complex defence — do not rely on it without
legal advice.

**ACCC immunity and leniency policy:**

The ACCC operates an immunity policy for the first party to report
cartel conduct. The ACCC also has a cooperation policy for parties
that come forward after the first immunity applicant.

**Practical steps for every tender review:**

- Does the business plan to bid alone, or in a consortium / joint bid?
- If consortium — are any members competitors? Could they bid
  independently?
- Is there a written consortium agreement with clear scope, governance,
  and competition law protocols?
- Has the business ever discussed pricing, bid strategy, or market
  allocation with a competitor in relation to this tender?

**Triaging cartel conduct risk:** Flag RED (with no delay) if there
is any suggestion of communication between competitors about pricing,
bid strategy, or market allocation. Flag YELLOW if the business is
considering a joint bid with a competitor and does not yet have legal
advice on the competition law implications. Even a preliminary
conversation between competitors about a potential joint bid can
create risk — competition law advice should be obtained before
that conversation occurs.

**ACCC cartel conduct guidance:**
https://www.accc.gov.au/business/competition-and-exemptions/cartels

### Competitive Neutrality

Under the Competition Principles Agreement (1995) endorsed by COAG
(Council of Australian Governments), government businesses that compete
with the private sector should not enjoy net competitive advantages
simply by virtue of government ownership.

**What this means for tender respondents:**

- If the procuring entity is a government-owned corporation (GOC) or
  state-owned enterprise (SOE) — such as Australia Post, NBN Co, state
  water authorities, or government-owned energy retailers — competitive
  neutrality principles may apply.
- If your business is a private sector entity competing against a
  government business for the same tender, check whether the GOC/SOE
  is subject to competitive neutrality obligations. If it is not (or
  if those obligations are not being enforced), the playing field may
  not be level.
- Competitive neutrality complaints can be made to the Australian
  Government Competitive Neutrality Complaints Office (AGCNCO) or
  equivalent state bodies.

**Triaging competitive neutrality risk:** Flag YELLOW if a government
business is a competitor for the tender and there are indications the
government entity is not subject to (or complying with) competitive
neutrality obligations. This is a strategic issue — not a legal bar to
bidding, but relevant to the commercial decision.

**AGCNCO:** https://www.pc.gov.au/agcnco

### Evaluation Criteria — Fair Application and Disappointed Tenderer Standing

Evaluation criteria must be disclosed and applied fairly. The leading
Australian authority is:

**Hughes Aircraft Systems International v Airservices Australia (1997)
146 ALR 1 (Federal Court of Australia).**

In this case, the Federal Court held that:

- A procuring entity owes a duty to treat all tenderers fairly and in
  accordance with the published evaluation criteria.
- A disappointed tenderer may have standing to challenge the procurement
  process — not under contract law (since the tender process is not a
  contract) but under the law of estoppel or as a breach of a duty of
  procedural fairness.
- The procuring entity must not apply undisclosed criteria, deviate from
  published criteria, or apply published criteria in a way that is
  inconsistent with the tender documents.

**Practical implications for respondents:**

- If you are considering bidding, review the evaluation criteria. Are
  they clear, measurable, and disclosed? If the criteria are vague
  ("innovation", "quality", "value-add") without any indication of how
  they will be assessed, flag YELLOW.
- If you are an unsuccessful bidder and the evaluation process appears
  to have been unfair — criteria not applied, undisclosed criteria used,
  or procedural irregularities — you may have standing to challenge the
  outcome. This is a solicitor referral.
- Probity advisers and probity auditors are now common in large
  government procurements. Their presence is a positive sign — it
  indicates the procuring entity is managing probity risk.

**Triaging evaluation criteria risk:** Flag YELLOW if evaluation
criteria are undisclosed, ambiguous, or appear to favour an incumbent.
Flag RED if the criteria are disclosed but there are indications the
procuring entity does not intend to apply them (e.g., an incumbent
has been involved in drafting the specifications). Flag GREEN if
the criteria are clearly stated with weightings, a probity adviser
is engaged, and the process appears transparent.

**Hughes Aircraft Systems v Airservices Australia:**
https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/1997/558.html

### Conditions of Tender — Strict Compliance

Conditions of tender are the rules of the game. They are typically
strictly applied — a non-compliant bid will be excluded.

**Common conditions of tender to check:**

- **Closing time and date:** Late bids are almost always rejected.
  Australian government tenders generally use electronic lodgement
  through AusTender or a state procurement portal. Allow for upload
  times, system failures, and the possibility of last-minute
  technical issues.
- **Form of response:** Must the response use a specified template?
  Are there page limits, font requirements, or formatting rules?
- **Mandatory requirements:** Some tender conditions are "mandatory"
  — failure to meet them means automatic exclusion. Others are
  "desirable" — non-compliance affects scoring but not eligibility.
  The distinction must be clearly understood.
- **Conforming bids only:** Some tenders explicitly state that
  non-conforming bids will not be considered. A bid that proposes
  alternative terms, deviates from the draft contract, or qualifies
  a mandatory requirement may be rejected.
- **Withdrawal and amendment of bids:** Can the respondent withdraw
  or amend a bid after submission? Usually, bids may be withdrawn
  before the closing time but not after. Some tenders allow
  clarification but not amendment.
- **Collateral warranties, parent company guarantees:** Does the
  tender require a parent company guarantee or performance guarantee?
  Can the business provide one?

**Triaging conditions of tender risk:** Flag YELLOW if the business
cannot meet a mandatory condition. Flag RED if compliance with a
condition would create unacceptable legal exposure (e.g., mandatory
indemnity, mandatory IP assignment). Note: seeking clarification
from the procuring entity is common and acceptable — most tender
processes have a formal clarification mechanism. But the answer
binds all respondents — treat clarifications as public information.

### IP in Proposals — Who Owns What

**This is a critical risk area unique to Australian law.**

**IP in the proposal itself:**

- Under Australian law, the respondent owns the intellectual property
  in its proposal unless there is a written assignment. There is no
  work-for-hire doctrine.
- The procuring entity receives a copy of the proposal — it does not
  receive ownership of the IP unless the tender conditions say so.
- **Check the tender conditions carefully.** Some government tenders
  include a term that says "all IP in proposals vests in the
  Commonwealth upon submission." This is aggressive — it means the
  business hands over ownership of its methodology, pricing models,
  technical solutions, and business know-how simply by submitting a bid.
  If the business does not win the tender, the procuring entity keeps
  the IP anyway. Flag RED.
- **Confidentiality of trade secrets:** Even where the tender does
  not claim ownership of proposal IP, the business should mark its
  proposal as "Commercial-in-Confidence" and include a cover letter
  asserting confidentiality. Government agencies are subject to
  freedom of information (FOI) requests — a proposal marked
  confidential may be exempt from FOI disclosure under the
  commercial affairs exemption, but this is not guaranteed.
- **FOI risk:** If the business is a government contractor, any
  information provided to the agency may be accessible under FOI.
  Assume your proposal could become public (or at least visible to
  a competitor who FOIs it). Do not submit anything in a proposal
  you would not want a competitor to read.

**IP in the contract deliverables:**

- If the tender includes a draft contract, review the IP provisions.
  Does the contract require assignment of IP in deliverables? (This
  is standard for custom-developed work for government.) Or does it
  only require a licence? (This may be acceptable for off-the-shelf
  products.)
- **Moral rights:** Under the Copyright Act 1968 (Cth), individual
  creators have moral rights. The draft contract should include a
  moral rights consent from all individuals who create copyright
  works under the contract.
- **Background IP:** The business will bring pre-existing IP to the
  engagement. The contract should acknowledge that background IP
  remains with the business and grant the procuring entity a licence
  to use it as needed.

**Triaging IP risk:** Flag RED if the tender conditions claim
ownership of proposal IP upon submission and the proposal contains
valuable proprietary methodology or trade secrets. Flag YELLOW if
IP treatment in the draft contract is ambiguous or incomplete.
Flag GREEN if the tender conditions acknowledge the respondent owns
proposal IP, the draft contract has clear IP assignment terms
(assigning only deliverables, not background IP), and a moral
rights consent is included.

### ACL s18 — Misleading or Deceptive Conduct in Proposals

Section 18 of the ACL prohibits conduct that is misleading or
deceptive, or likely to mislead or deceive. It applies to tender
responses — claims made in a proposal about capability, experience,
methodology, or pricing must be accurate and not misleading.

**Key risks in tender responses:**

- **Capability claims:** "We have delivered over 100 projects of this
  type" — is this true? Can it be substantiated? If challenged, the
  business must be able to prove the claim.
- **Personnel claims:** "Our team includes [named expert]" — is that
  person actually assigned to the project, or are they just on the
  bench? A proposal that names key personnel who will not in fact be
  working on the project may be misleading.
- **Methodology claims:** "Our proprietary methodology has been
  independently validated" — by whom, when, and on what basis?
- **Experience claims:** "We have worked with [named clients]" — did
  the business actually perform that work? Is the business relying
  on the experience of personnel who have since left?
- **Passing off subcontractor capability as own capability:** If the
  business relies on a subcontractor to deliver the work, the
  proposal must disclose this. Claiming the subcontractor's
  capability as the business's own may be misleading.
- **Pricing claims:** "Our pricing is the most competitive in the
  market" — this is a comparative claim. Can it be substantiated?

**ACL s18 is strict liability** — no intent to mislead is required.
If the effect of a statement is misleading, it breaches s18. The
ACCC can seek penalties and the procuring entity may have a claim
for misleading conduct in pre-contractual negotiations.

**Triaging s18 risk:** Flag YELLOW if the proposal contains strong
capability, experience, or methodology claims that need substantiation.
Flag RED if the proposal contains claims the business cannot
substantiate but intends to rely on to win the tender. All claims
in a proposal should be checked against evidence before submission.

### GST — Pricing Clarity

GST adds 10% to the price of most supplies in Australia. In tender
responses, pricing clarity is critical.

- **GST-inclusive or GST-exclusive?** The tender documents should
  specify. If they are silent, the default assumption under the
  A New Tax System (Goods and Services Tax) Act 1999 (Cth) is that
  prices are GST-inclusive — which may not be what the respondent
  intends.
- **Government procurement:** Commonwealth government procurement
  typically requires pricing to be GST-exclusive (the GST is added
  as a separate line item). State procurement varies.
- **Tax invoices:** The contract should require the procuring entity
  to accept tax invoices and the respondent to issue compliant
  tax invoices for the recipient to claim input tax credits.
- **Going concern exemption:** If the tender is for the sale of a
  business as a going concern, the supply may be GST-free. This
  requires specific conditions and the parties must agree in
  writing.
- **Cross-border supplies:** If the respondent is not an Australian
  resident or is not registered for GST, reverse charge rules may
  apply — the Australian recipient may need to self-assess GST.

**Triaging GST risk:** Flag YELLOW if the tender documents are silent
on GST treatment or if the pricing schedule is ambiguous about whether
amounts are GST-inclusive or exclusive. Flag YELLOW if the respondent
is an overseas entity and GST treatment is unclear.

### Local Content Requirements — Australian Industry Participation

Some Australian government procurements require respondents to submit
an Australian Industry Participation (AIP) plan. This is particularly
common for:

- Commonwealth procurements over $20 million (AIP Plan required)
- Defence procurements (Australian Industry Capability — AIC — program)
- State government major projects (varies by state)

**What an AIP plan requires:**

- Details of how the respondent will provide Australian industry with
  full, fair, and reasonable opportunity to participate in the project.
- Identification of Australian suppliers and subcontractors.
- Commitment to using Australian standards and Australian-sourced
  materials where competitive.
- For defence — AIC plans require demonstrating how the project will
  build Australian industrial capability.

**Triaging local content risk:** Flag YELLOW if an AIP plan is
required but the business has not previously prepared one. AIP
plans are not onerous for most respondents — they primarily require
disclosure of existing supply chain arrangements — but they take
time to prepare. Flag YELLOW if the business cannot meet a
mandatory local content percentage.

**Australian Industry Participation Authority:**
https://www.industry.gov.au/australian-industry-participation

### Modern Slavery Reporting

The Modern Slavery Act 2018 (Cth) requires entities with annual
consolidated revenue of $100 million or more to report annually on
modern slavery risks in their operations and supply chains.

**In tender documents:**

- Some government and large corporate tenders require the respondent
  to confirm whether it is required to report under the Modern
  Slavery Act and, if so, to provide a copy of its modern slavery
  statement.
- Some tenders require the respondent to warrant compliance with
  modern slavery laws and to ensure subcontractors comply.
- Even below the $100 million threshold, a respondent may be asked
  about modern slavery risks in its supply chain — particularly
  where goods are sourced from high-risk jurisdictions.

**Triaging modern slavery risk:** Flag YELLOW if the business
reports under the Modern Slavery Act and its statement is not
current or is due for renewal during the tender period. Flag
YELLOW if the tender requires modern slavery warranties that the
business cannot give (e.g., because it has not audited its
subcontractors). This is rarely a RED — it is typically a
disclosure and process issue, not a deal-breaker.

**Modern Slavery Act 2018 (Cth):**
https://www.austlii.edu.au/au/legis/cth/consol_act/msa2018164/

**Modern Slavery Statements Register:**
https://modernslaveryregister.gov.au

### Insurance Requirements

Australian tenders typically specify minimum insurance requirements.
Common requirements:

| Insurance Type | Typical Coverage (AUD) |
|---|---|
| Public liability | $10M–$20M per occurrence |
| Professional indemnity | $2M–$10M per claim and in the aggregate |
| Workers compensation | As required by state legislation |
| Cyber insurance | $2M–$5M (increasingly common in IT tenders) |
| Product liability | $10M–$20M (for goods supply) |

**Key points:**

- **Professional indemnity — claims made policies:** In Australia,
  professional indemnity insurance is written on a "claims made"
  basis — it covers claims made during the policy period, not
  claims arising from incidents during the policy period. The
  tender may require run-off cover for a period (commonly 7 years)
  after the engagement ends. Check whether your existing policy
  provides this or whether an additional premium is required.
- **Subcontractor insurance:** If the business uses subcontractors,
  the tender may require the business to ensure subcontractors
  hold equivalent insurance. This can be difficult to enforce
  in practice.
- **Evidence of insurance:** The tender may require certificates
  of currency to be submitted with the bid. Ensure these are
  current and available.
- **Gap between existing coverage and required coverage:** If the
  business's existing insurance is below the tender requirements,
  flag YELLOW. Bridging the gap may require a policy increase
  or additional coverage — this takes time and costs money.

**Triaging insurance risk:** Flag YELLOW if the required coverage
exceeds the business's existing insurance. Flag YELLOW if professional
indemnity run-off cover is required and not currently in place. Flag
GREEN if all insurance requirements are within the business's current
coverage.

### Indemnities — Proportionate Liability Interaction

Indemnity clauses in Australian tender documents and draft contracts
must be read against the background of proportionate liability
legislation.

**Proportionate liability — the key principle:**

Most Australian states (NSW, VIC, QLD, WA, TAS, ACT) have enacted
proportionate liability legislation for claims involving economic
loss or property damage arising from a failure to take reasonable
care. Under these regimes:

- A defendant is only liable for its proportionate share of the
  loss — not jointly and severally liable for the whole amount.
- This applies regardless of what the contract says for claims
  within the scope of the legislation.

**Indemnity clauses that conflict with proportionate liability:**

- An indemnity that requires the respondent to indemnify the
  procuring entity for "all loss" — including loss caused by the
  procuring entity's own negligence — may be reduced by
  proportionate liability. The court may limit the indemnity to
  the respondent's proportionate share.
- "Indemnify against all claims, losses, and liabilities however
  arising" — this is a very broad indemnity. It may be read down
  by proportionate liability legislation. But don't rely on that.
  Flag RED if the indemnity is open-ended and covers the procuring
  entity's own negligence.
- **Capped indemnities:** An indemnity that is capped (e.g., at
  the contract value or a multiple of fees) is more manageable
  than an uncapped indemnity. Flag YELLOW if indemnities are
  uncapped — assess the quantum of potential exposure.

**Common indemnities in government tenders:**

| Indemnity | Market Position |
|---|---|
| IP infringement | Standard — respondent indemnifies procuring entity for IP claims arising from deliverables |
| Personal injury / property damage | Standard — mutual or fault-based |
| Third-party claims | Check scope — should be limited to respondent's negligence or breach |
| Data breach | Increasingly common — respondent indemnifies for data breach caused by respondent's failure |
| Tax / GST | Each party responsible for its own |

**Triaging indemnity risk:** Flag RED if the respondent is asked to
indemnify the procuring entity for the procuring entity's own
negligence, wilful misconduct, or breach of law. Flag RED if
indemnities are uncapped and the potential exposure is material
relative to contract value. Flag YELLOW if indemnities are one-sided
(respondent gives all, procuring entity gives none). Flag GREEN if
indemnities are mutual, capped, and limited to the indemnifying
party's own acts or omissions.

## Counterparty Context

**Commonwealth Government:** Expect standard terms. Commonwealth
contracts use the Department of Finance's Contract Management
Guide and Procurement Rules. The Commonwealth will not negotiate
boilerplate. Focus on material risks — IP, indemnities, insurance
— and whether the business can comply. Be careful with FOI — your
proposal may not stay confidential.

**State / Territory Government:** Each state has its own procurement
framework. Standard terms vary. NSW and Victoria have relatively
balanced contracts. Smaller states may use less sophisticated
templates. Check whether state-specific policies apply (e.g.,
NSW's Jobs First policy, Victoria's Local Jobs First policy).

**Local Government:** Generally less formalised than state or
Commonwealth. Tender documents may be less polished — but this does
not mean the legal obligations are lower. Local governments are
still subject to probity obligations and the ACL.

**Private Sector:** Commercial tenders are not subject to the CPRs
or state procurement frameworks. But ACL s18, competition law, and
contract law still apply. Private sector tenders may have more
aggressive commercial terms — review carefully.

**Defence:** Defence procurement has unique requirements — security
clearances, ITAR and export controls, Australian Industry Capability
(AIC) plans, and Defence-specific contracting templates (ASDEFCON).
Defence tenders require specialist review. Flag for solicitor
attention as a matter of course.

## What This Skill Does Not Do

- It does not provide legal advice. It reviews and surfaces risks for
  solicitor attention.
- It does not prepare a bid response. It identifies risks in the
  tender documents and risks the business should manage in its
  response.
- It does not conduct a commercial assessment of whether the bid is
  worth pursuing. It identifies legal and compliance risks that inform
  that decision.
- It does not provide competition law clearance for a consortium bid.
  This requires specialist legal advice.
- It does not draft or negotiate the resulting contract. It reviews
  the draft contract in the tender documents and flags issues.
- It does not conduct PPSR, ASIC, or other due diligence searches.
  It flags when searches are needed.
- It does not guarantee that a proposal complies with all applicable
  laws or that the business will be eligible or successful.

## Output Format

Use the GREEN / YELLOW / RED format above. Always include:

- The triage classification with colour
- A summary of the procuring entity, tender type, and scope
- Specific flagged items with clause or section references
- Australian-specific analysis for each of the checks above that is
  relevant to the tender
- Clear next steps — proceed, escalate, or stop
- No bid/no-bid recommendation is commercial and outside scope — but
  legal and compliance impediments to bidding should be stated clearly

## Reference

- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act, ACL, contract law, PPSR, key cases, foreign investment
- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL detail, consumer guarantees, unfair terms, enforcement
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md` — legal system, regulators, terminology
- Competition and Consumer Act 2010 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/
- Commonwealth Procurement Rules: https://www.finance.gov.au/government/procurement/commonwealth-procurement-rules
- Hughes Aircraft Systems International v Airservices Australia (1997) 146 ALR 1: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/1997/558.html
- Modern Slavery Act 2018 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/msa2018164/
- Copyright Act 1968 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- ACCC Cartel Conduct: https://www.accc.gov.au/business/competition-and-exemptions/cartels
- AGCNCO (Competitive Neutrality Complaints): https://www.pc.gov.au/agcnco
- AusTender: https://www.tenders.gov.au
- Australian Industry Participation: https://www.industry.gov.au/australian-industry-participation
- Modern Slavery Statements Register: https://modernslaveryregister.gov.au
