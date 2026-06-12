---
name: feature-risk-au
description: >
  Australian product feature risk assessment against the ACL — goes beyond launch review
  to assess how new features interact with consumer guarantees (acceptable quality s54,
  fit for purpose s55, due care and skill s60), product safety regulation (mandatory
  safety standards, product bans, recall obligations), privacy/APP compliance for
  data-collecting features, accessibility (DDA 1992, WCAG), financial services triggers
  (AFSL), vulnerable consumer protection, dark patterns (ACCC enforcement), subscription
  features (ACCC v Adobe), AI/automated decision-making risks (OAIC guidance, s18),
  and age-restricted content (eSafety). Use when someone says "feature risk", "new
  feature assessment", "does this feature have legal issues", or "product risk scan".
argument-hint: "[describe the feature — what it does, who it targets, what data it collects]"
---

# Product Feature Risk Assessment (Australia)

## Purpose

Launching a new product feature triggers a web of overlapping Australian regulatory
obligations. This skill goes beyond the pre-launch checklist in `launch-review-au` to
assess how a specific feature interacts with the full spectrum of consumer law, product
safety, privacy, accessibility, financial services, and emerging regulatory frameworks.

**This skill is for product teams, engineers, and designers** who need to understand
the legal risk profile of a feature before committing development resources — not just
before launch. It complements `launch-review-au` (comprehensive pre-launch scan),
`quick-check-au` (rapid ACL triage), and `marketing-review-au` (claims analysis).

## Load the Reference

Before reviewing, read:

1. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL provisions, consumer
   guarantees, product liability, product safety regime, enforcement framework
2. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — AFSL triggers,
   Corporations Act, competition law context
3. The practice profile at `~/.claude/plugins/config/legal_au/product/CLAUDE.md`
   → `## Risk appetite`, `## Consumer-facing posture`, `## Feature risk tolerance`

If the practice profile doesn't exist, say:

> I need your feature risk posture first. Run the cold-start interview or tell me:
> - Who are your users (consumers, businesses, under-18s, vulnerable groups)?
> - What data does this feature collect or process?
> - Does the feature involve payments, financial products, or regulated services?
> - Who is your product counsel or escalation contact?
>
> I'll calibrate the review from there.

## The Review Framework

### 1. Consumer Guarantees Interaction — How the Feature Touches ACL Guarantees

Every new feature potentially interacts with the consumer guarantees in ACL Part 3-2,
Division 1. These guarantees cannot be excluded for consumers.

#### 1a. Acceptable Quality (s54)

Goods must be of acceptable quality — fit for all purposes for which goods of that
kind are commonly supplied, free from defects, safe, durable, and acceptable in
appearance and finish.

**Feature risk questions:**

- Could the feature introduce bugs, crashes, or instability that renders the product
  not of "acceptable quality"?
- Does the feature degrade performance in a way a reasonable consumer wouldn't expect?
- If the feature is a new hardware product or physical good — does it meet any
  applicable Australian or international safety standards?
- Does the feature have a meaningful durability expectation? (What happens if it
  breaks after 6 months?)
- For software: does the feature introduce security vulnerabilities?

**Risk indicators:**

- 🟡 Beta/experimental features labelled as production-ready
- 🟡 Features that significantly drain battery, data, or device resources without
  disclosure
- 🔴 Features known to be buggy or unstable pushed to consumers

#### 1b. Fit for Disclosed Purpose (s55)

If you say the feature does X, it must do X. This includes marketing claims,
documentation, onboarding flows, and sales demos.

**Feature risk questions:**

- What does the feature claim to do? (Check all: website, app store listing, in-app
  copy, help docs, sales collateral)
- Does it actually do that for all users in all supported configurations?
- If the feature relies on third-party APIs or services, what happens when those
  dependencies fail?
- Are there known edge cases where the feature doesn't work as described?

**Risk indicators:**

- 🟡 Feature works "most of the time" but has known failure modes
- 🟡 Feature claims to integrate with services but the integration is unreliable
- 🔴 Feature described as doing something it demonstrably cannot do

#### 1c. Due Care and Skill (s60) — Services

If the feature delivers a service (SaaS, consulting output, AI-generated content,
professional service), it must be provided with due care and skill.

**Feature risk questions:**

- Does the feature produce output that a user might reasonably rely on?
- If the output is wrong, what is the consequence? (Financial loss, health risk,
  legal consequence)
- Is there a human review step for high-stakes outputs?
- What disclaimers and limitations are presented to the user?

**Risk indicators:**

- 🔴 AI-generated professional advice (legal, financial, medical) without human review
- 🔴 Automated decisions with legal or financial consequences
- 🟡 Features presented as professional-grade that rely on unverified algorithms

### 2. Product Safety Regulation (ACL Part 3-3)

The ACL contains a comprehensive product safety framework — separate from and in
addition to the consumer guarantees.

#### 2a. Mandatory Safety Standards (ss104-105)

The Commonwealth Minister can prescribe mandatory safety standards for specific
consumer goods. These have the force of law. Supplying goods that do not comply is
an offence.

**Currently regulated categories include:** children's toys, cots, bicycles, helmets,
flotation devices, sunglasses, cosmetics ingredients, electrical goods, and many
others. Check whether the feature involves any product category subject to a mandatory
standard.

**Feature risk questions:**

- Is the feature a physical product or associated with one?
- Is the product category regulated by a mandatory safety standard?
- Has compliance been tested and certified?

#### 2b. Product Bans (s109)

The Minister can impose interim or permanent bans on consumer goods that may cause
injury. Supplying banned goods is an offence.

#### 2c. Voluntary Recall Obligations (ss128-129)

If a supplier becomes aware that goods may have caused or may cause injury, they must
notify the ACCC within **2 days** of becoming aware. This is a mandatory reporting
obligation — failure to notify is a criminal offence.

**Feature risk questions:**

- Does the feature collect user feedback or error reports that could surface safety
  issues?
- Is there a process for escalating safety reports to a person who understands the
  s128-129 reporting obligations?
- Does the feature involve products that have caused injury or safety complaints
  in other markets?

### 3. Privacy and Data Handling — APP Compliance

Features that collect, store, or process personal information trigger Privacy Act 1988
(Cth) obligations under the Australian Privacy Principles (APPs).

#### 3a. Collection (APP 3-5)

- Is the feature collecting personal information it doesn't need?
- Is there a collection notice at the point of collection?
- Is collection by fair and lawful means?

#### 3b. Consent and Notice (APP 6-7)

- Does the feature use data for a secondary purpose without consent?
- If the feature uses data for analytics, AI training, or personalisation — has
  this been disclosed and consented to?
- Is consent opt-in (not pre-ticked)?

#### 3c. Cross-Border Disclosure (APP 8)

- Does the feature send data offshore? (Cloud hosting location, CDN, third-party
  API, analytics provider, AI model inference endpoint)
- If yes, has APP 8 been addressed? The Australian entity remains accountable for
  offshore data handling.
- Are the offshore recipients in jurisdictions with adequate privacy protections?

#### 3d. Notifiable Data Breaches (NDB Scheme)

- Does the feature increase the attack surface? (New database, new API, new
  third-party integration)
- Is there an NDB response plan covering the feature?
- Are there mechanisms to detect breaches affecting the feature's data?

### 4. Accessibility — Disability Discrimination Act 1992 (Cth)

The DDA makes it unlawful to discriminate against people with disability in the
provision of goods, services, and facilities. This extends to websites, apps, and
digital products.

**Feature risk questions:**

- Can the feature be used with a screen reader?
- Does it rely solely on colour to convey information?
- Is it keyboard-navigable?
- Does video or audio content have captions/transcripts?
- Does it meet WCAG 2.1 Level AA? (This is the de facto standard — not legislated
  but adopted by Australian government and referenced in Australian Human Rights
  Commission guidance)

**Enforcement:** The Australian Human Rights Commission (AHRC) can investigate
complaints and make declarations. While DDA penalties are less aggressive than ACL
penalties, accessibility complaints are increasingly common and the AHRC has been
active on digital accessibility. The 2024 DDA reforms strengthened protections.

**Risk indicators:**

- 🔴 Feature entirely inaccessible to screen reader users
- 🔴 Core feature functionality gated behind visual or motor interactions with no
  alternative
- 🟡 Feature meets some but not all WCAG 2.1 Level AA criteria

### 5. Financial Services — AFSL Triggers

If the feature involves payments, lending, insurance, financial advice, or anything
that could be characterised as a "financial product" or "financial service", the
*Corporations Act 2001 (Cth)* Chapter 7 may require an **Australian Financial Services
Licence (AFSL)**.

**Feature risk questions:**

- Does the feature process or hold customer funds?
- Does it offer credit, instalment payments, or buy-now-pay-later?
- Does it provide financial advice or recommendations?
- Does it facilitate investments, trading, or insurance?
- Does it involve crypto assets, tokens, or digital wallets?

**Risk indicators:**

- 🔴 Feature processes payments without an AFSL or AFSL exemption
- 🔴 Feature provides investment recommendations (robo-advice)
- 🟡 Feature offers stored value or wallet functionality
- 🟡 Feature touches BNPL, lending, or credit assessment

**Note:** ASIC regulates this space. The regulatory perimeter for "financial product"
is broad and ASIC has been active on crypto, fintech, and embedded finance.

### 6. Vulnerable Consumers — ACCC Priority

The ACCC identifies protection of vulnerable consumers as a **standing enforcement
priority**. Vulnerable consumers include children, elderly people, people with
disability, people in financial distress, and people in remote or Indigenous
communities.

**Feature risk questions:**

- Does the feature target or is it likely to attract children or teenagers?
- Does it involve in-app purchases, loot boxes, or other monetisation of minors?
- Does it use language or UX patterns that might confuse elderly users?
- Does it target users in financial distress (payday lending features, high-cost
  credit, debt management)?
- Does it use gamification or persuasive design that could encourage excessive use
  or spending?

**Risk indicators:**

- 🔴 In-app purchases accessible to children without parental controls
- 🔴 Features that exploit cognitive biases in vulnerable users
- 🟡 Gamification mechanics that encourage compulsive behaviour
- 🟡 Features marketed to financially distressed consumers

### 7. Dark Patterns — ACCC Enforcement

The ACCC has identified dark patterns — manipulative design techniques that push
users toward decisions they wouldn't otherwise make — as an enforcement area.
Dark patterns can breach s18 ACL (misleading conduct) and the unfair contract
terms provisions.

**Common dark patterns:**

| Pattern | Description | Risk |
|---|---|---|
| Hidden costs | Costs revealed late in checkout | 🔴 Drip pricing — ACCC priority |
| Forced continuity | Free trial converts to paid without adequate notice | 🔴 *ACCC v Adobe* — $5M+ penalty |
| Confusing cancellation | Harder to cancel than to sign up | 🔴 ACCC enforcement priority |
| Pre-ticked boxes | Additional items added by default | 🔴 Clear s18 issue |
| Confirm shaming | Guilt-tripping users who decline | 🟡 Emerging ACCC focus |
| Trick questions | Confusing wording to induce a particular choice | 🟡 |
| Interface interference | Obscuring or minimising important information | 🔴 if it misleads |
| Nagging | Repeated prompts to take an action | 🟡 |

**Feature risk questions:**

- Is it as easy to cancel/opt-out as it was to sign up/opt-in?
- Are default settings pro-consumer or pro-business?
- Are all costs disclosed before the user commits?
- If there is a free trial, is the conversion to paid clear, timed, and consented?

### 8. Subscription Features — ACCC v Adobe

The ACCC has taken specific action against subscription practices. In 2024, the ACCC
instituted proceedings against Adobe for allegedly misleading consumers about
subscription plans (*ACCC v Adobe*).

**Key requirements for subscription features:**

- **Upfront disclosure:** Total cost, billing frequency, and minimum term must be
  disclosed before the consumer commits
- **Auto-renewal:** Must be clearly disclosed and consented to — not buried in terms
- **Cancellation:** Must be straightforward — no unreasonable barriers (phone-only
  cancellation, multiple steps, hidden cancellation flows)
- **Pre-cancellation notice:** Consider notifying consumers before auto-renewal
- **Free trial conversion:** Clear notice before the trial ends and payment begins

**Risk indicators:**

- 🔴 Auto-renewal without clear opt-in consent
- 🔴 Cancellation is materially harder than sign-up
- 🔴 Free trial converts to paid without pre-conversion notice
- 🟡 Annual plans that auto-renew without reminder

### 9. AI and Automated Decision-Making Features

AI features present novel regulatory risk in Australia. Multiple regulators have
published guidance.

#### 9a. OAIC Guidance on Automated Decision-Making

The OAIC (Office of the Australian Information Commissioner) has published guidance
on privacy and automated decision-making. Key principles:

- **Transparency:** Individuals should know when a decision affecting them is made
  by an automated system
- **Explainability:** There should be meaningful information about how the system works
- **Contestability:** There should be a mechanism to challenge automated decisions
- **Accuracy:** Personal information used in automated decisions must be accurate
  (APP 10)

#### 9b. ACL s18 and AI

If an AI feature produces output that is factually wrong, and a reasonable consumer
would rely on it, that may breach s18 ACL. This is the **AI hallucination problem**:

- If the AI output is presented as factual and it is wrong → s18 risk
- If the AI output is clearly labelled as experimental/for entertainment only →
  lower risk (but still not zero)
- If the AI feature makes decisions with legal, financial, or health consequences →
  high risk

#### 9c. AI Features Checklist

| Check | Question |
|---|---|
| Disclosure | Is it clear to users that the feature uses AI? |
| Accuracy | What is the error rate? What happens when it's wrong? |
| Reliance | Would a reasonable user rely on the output for important decisions? |
| Bias | Has the model been tested for bias against protected groups? |
| Data | What data is the AI trained on? Is it lawful to use? Does it include personal information? |
| Accountability | Who is responsible when the AI makes a mistake? |
| Terms | Do ToS disclaimers address AI-specific risks? |

**Risk indicators:**

- 🔴 AI provides advice that could cause harm if wrong (legal, medical, financial)
- 🔴 AI output presented as factual without accuracy disclaimer
- 🔴 AI makes automated decisions affecting individuals' rights without transparency
- 🟡 AI feature uses personal information for training without consent

### 10. Age-Restricted Content and eSafety

If the feature involves content that may be age-restricted or harmful:

#### 10a. Classification

The *Classification (Publications, Films and Computer Games) Act 1995 (Cth)*
establishes the National Classification Scheme. Digital content may require
classification.

#### 10b. eSafety Commissioner

Under the *Online Safety Act 2021 (Cth)*, the eSafety Commissioner has powers to
order removal of:

- Cyberbullying material targeting Australian children
- Adult cyber abuse (seriously harmful to an Australian adult)
- Intimate images shared without consent (image-based abuse)
- Class 1 and Class 2 material (refused classification / restricted content)

#### 10c. Age Assurance

If the feature involves content that may be accessed by minors, consider:

- Does the feature have age-gating or age verification?
- Is the feature likely to attract users under 18?
- Does the feature expose minors to harmful or age-inappropriate content?

**Risk indicators:**

- 🔴 Feature allows minors to access restricted or harmful content without age
  verification
- 🔴 User-generated content without moderation or reporting mechanisms
- 🟡 Feature targets youth audience without safety-by-design considerations

## Output Format

```markdown
## Feature Risk Assessment: [Feature Name]

**Date:** [today]
**Reviewer context:** ACL, Privacy Act, DDA, Corporations Act, Online Safety Act
**Risk posture:** [from practice profile]

### Executive Summary

[2-3 sentences — overall risk, top 2-3 issues, go / go-with-conditions / redesign]

### Risk Register

| # | Risk | Severity | Regulatory Basis | Mitigation |
|---|---|---|---|---|
| 1 | [specific risk] | 🔴/🟡/🟢 | [s54 ACL / APP 6 / DDA / AFSL] | [concrete action] |

### Consumer Guarantees Analysis

**Acceptable quality (s54):** [assessment]
**Fit for purpose (s55):** [assessment]
**Due care and skill (s60, if services):** [assessment]
**Express warranties (s59):** [assessment]

### Privacy Impact

- **New data collected:** [list]
- **APP implications:** [specific APP articles triggered]
- **Cross-border disclosure:** [if applicable, where and under what safeguards]
- **NDB exposure:** [new breach vectors introduced]

### Accessibility (DDA)

- **WCAG 2.1 Level AA:** [compliant / partially compliant / non-compliant]
- **Key barriers:** [specific accessibility issues]
- **Remediation required:** [what needs to change]

### Specialised Risk Areas

[Include only sections that apply]

**Financial Services:**
- AFSL trigger? [Yes/No — explain]
- ASIC regulatory exposure: [describe]

**AI / Automated Decisions:**
- AI disclosure present? [Yes/No]
- Accuracy / hallucination risk: [describe]
- OAIC ADM guidance compliance: [assessment]

**Dark Patterns:**
- [Pattern identified] — [description] — 🔴/🟡
- [Remediation]

**Vulnerable Consumers:**
- [Risk identified] — [affected group] — 🔴/🟡
- [Mitigation]

**Subscription Features:**
- [Risk identified] — 🔴/🟡
- [Adobe compliance check: upfront disclosure / easy cancellation / pre-renewal notice]

### Decision

[ ] Proceed — all risks acceptable or mitigated
[ ] Proceed with changes — [list required design/code changes]
[ ] Redesign required — [blocking issue, describe what needs to change]

### Responsible Team

- **Product:** [owner]
- **Engineering:** [owner]
- **Legal review:** [recommended / not required]

---

**This is not legal advice.** It is a feature risk assessment against Australian
consumer, privacy, accessibility, financial services, and online safety regulation.
Brief your solicitor before launching features with identified high-severity risks.
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md`
- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md`
- Competition and Consumer Act 2010 (Cth), Schedule 2 (ACL), Parts 3-2, 3-3, 3-5
- Privacy Act 1988 (Cth), Australian Privacy Principles (APPs), NDB Scheme
- Disability Discrimination Act 1992 (Cth)
- Corporations Act 2001 (Cth), Chapter 7 (financial services and AFSL)
- Online Safety Act 2021 (Cth)
- Classification (Publications, Films and Computer Games) Act 1995 (Cth)
- OAIC guidance on automated decision-making: https://www.oaic.gov.au
- ACCC dark patterns enforcement: https://www.accc.gov.au
- ACCC v Adobe — subscription practices: https://www.accc.gov.au
- eSafety Commissioner: https://www.esafety.gov.au
- Australian Human Rights Commission — digital accessibility: https://humanrights.gov.au
- WCAG 2.1: https://www.w3.org/TR/WCAG21/
- `~/.claude/plugins/config/legal_au/product/CLAUDE.md` (practice profile)
