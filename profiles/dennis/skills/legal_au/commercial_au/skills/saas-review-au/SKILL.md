---
name: saas-review-au
description: >
  Australian SaaS and MSA review — GREEN / YELLOW / RED triage for inbound
  software-as-a-service agreements, master services agreements, and cloud
  subscription contracts under Australian law. Covers ACL unfair terms,
  privacy and data sovereignty, GST, IP ownership, limitation of liability,
  and data portability. Use when someone says "SaaS review", "MSA review",
  "software terms", "cloud agreement", "X-as-a-service contract",
  "subscription agreement", or "can I sign this SaaS contract".
argument-hint: "[paste or attach SaaS/MSA agreement]"
---

# SaaS / MSA Review (Australia)

## Purpose

Australian businesses sign SaaS agreements daily — often without realising they
contain terms void under Australian law. An "as-is" clause, a one-sided
termination right, or an offshore data hosting provision without APP 8
safeguards can be a time bomb. This skill triages inbound SaaS and MSA
agreements against Australian statutory protections, flagging what's
unenforceable, what's risky, and what needs a solicitor's eyes.

**The goal:** a GREEN agreement should be safe to sign. A YELLOW flags specific
terms a solicitor should review. A RED stops — the agreement has terms void
under Australian law or exposure the business shouldn't accept.

**Australian context applies throughout.** The Competition and Consumer Act
2010 (Cth) Schedule 2 — the Australian Consumer Law (ACL) — applies to B2B
software contracts where the customer is a small business (≤100 employees or
<$10M annual turnover since November 2023). The Privacy Act 1988 (Cth),
including the Notifiable Data Breaches (NDB) scheme, governs personal
information handling. GST applies to taxable supplies of software. Contract
construction follows Australian common law (Codelfa Construction v State Rail
Authority [1982] HCA 24).

## Load the Reference

Before triaging anything, read:

1. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act,
   ACL, contract law, PPSR, key cases
2. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL specifics,
   guarantees, unfair terms, enforcement
3. The practice profile at `~/.claude/plugins/config/legal_au/commercial/CLAUDE.md`
   → `## Playbook` → `SaaS/MSA triage positions`

If the practice profile doesn't exist yet, say:

> I need your team's SaaS playbook before I can triage. Run the cold-start
> interview to set it up, or tell me your default positions on:
> - Acceptable governing law and jurisdiction
> - Maximum liability cap tolerance (and whether uncapped for IP breach,
>   confidentiality, or data breach)
> - Data hosting jurisdiction requirements (Australia-only, Five Eyes, any)
> - IP ownership positions (who owns improvements, customisations, data)
> - Auto-renewal tolerance and notice periods
> - Any "never accept" terms
>
> I'll record them and apply them consistently from then on.

## The Triage

Classify the SaaS agreement into three buckets:

### GREEN — Route to Signature

The agreement satisfies every position in the team's playbook. No term triggers
a RED flag. No Australian statutory protection appears to be breached. GREEN is
the only path to signature without solicitor review.

**GREEN requires a configured playbook.** Do not issue GREEN against defaults.
YELLOW is the right call when positions are missing — it surfaces to a human.

**Output:**

```markdown
## SaaS Triage: [Provider / Product]

GREEN — route to signature

### Executive Summary
No red flags identified under the playbook or Australian law. Route for signature.

| Check | Status | Notes |
|---|---|---|
| Governing law | [NSW / Vic / etc.] | Matches profile |
| Data hosting | [Australia / jurisdiction] | APP 8 compliant |
| Liability cap | [$X or Xx fees] | Within tolerance |
| IP ownership | [position] | Acceptable |
| Auto-renewal | [term + notice] | Disclosed and reasonable |
| Termination | [for cause / convenience] | Balanced |
| GST | Addressed | Tax invoice provision present |
| ACL carveouts | Present | Consumer guarantees preserved |

**Next step:** Route for signature.
```

### YELLOW — Solicitor Review Needed

One or more terms deviate from the playbook but are not categorical
deal-breakers, OR a term appears that the playbook doesn't address, OR an
Australian-specific statutory risk is present but assessable. Surface each
item individually.

**Output:**

```markdown
## SaaS Triage: [Provider / Product]

YELLOW — solicitor review

### Items for Review

**1. [Issue]** — Clause [X]
   What: [one line]
   Why flagged: [which playbook position, or "playbook silent", or statutory risk]
   **Risk:** [🔴/🟠/🟡/🟢]  **Biz impact:** [details]
   Suggested resolution: [accept / push back / our paper]

### Everything Else Passes

| Check | Status |
|---|---|
| [checks that passed] | ✓ |

**Next step:** Discuss flagged items with [GC / solicitor], then route.
```

### RED — Stop, Talk to a Solicitor First

The agreement hits a "never accept" position, contains terms likely void under
the ACL, or creates statutory exposure the business should not wear.

**Output:**

```markdown
## SaaS Triage: [Provider / Product]

RED — do not sign, escalate to solicitor

### Critical Issues

**1. [Issue]** — Clause [X]
   > "[exact quote]"
   Why this is a problem: [specific risk; cite playbook position or statutory provision]
   **Risk:** 🔴  **Biz impact:** [details]
   Recommended response: [use our paper | push back | walk]

**Next step:** Escalate to [GC / named solicitor]. Do not proceed.
```

## Australian-Specific Checks

These checks fire on every SaaS/MSA review. They are jurisdiction-specific and
would not appear in a US playbook.

### ACL s18 — Misleading or Deceptive Conduct

Section 18 of the ACL is the single most dangerous provision in Australian
commercial law. It prohibits conduct that is misleading or deceptive, or likely
to mislead or deceive — no intent required, strict liability.

**In SaaS agreements, s18 risks arise from:**

- **Feature claims:** If the provider claims "99.9% uptime" or "unlimited
  storage" in marketing materials but the SLA or fair use policy materially
  qualifies those claims, the dominant message may be misleading (ACCC v TPG
  Internet [2013] HCA 54 — fine print cannot correct a misleading headline).
- **\"Enterprise-grade security\" without detail:** If the agreement disclaims
  all security warranties but the provider's website claims bank-grade
  encryption, that's a s18 problem.
- **Silence:** If the provider knows the software won't integrate with the
  customer's existing stack but stays silent, silence can breach s18 where it
  would correct a false impression.

**Triaging s18 risk:** Flag YELLOW if there's a gap between marketing claims
and SLA terms. Flag RED if the gap is material and the customer relied on the
marketing in procurement.

### ACL ss23-28 — Unfair Contract Terms

Since November 2023, the UCT regime applies to small business contracts
(≤100 employees or <$10M annual turnover) with significant penalties — up to
the greater of $50M, 3x the benefit obtained, or 30% of adjusted turnover.

A term is unfair if it:
1. Causes significant imbalance in the parties' rights and obligations
2. Is not reasonably necessary to protect the provider's legitimate interests
3. Would cause financial or other detriment to the customer if relied on

**Common UCT risks in SaaS agreements:**

- **Auto-renewal without adequate notice:** Automatic renewal for 12 months
  with no cancellation window is an ACCC enforcement priority. The term must
  be transparent — a buried auto-renewal clause in a 40-page agreement is a
  strong UCT candidate.
- **One-sided termination for convenience:** The provider can terminate for any
  reason on 30 days' notice; the customer is locked in for the full term.
- **Unilateral price variation:** The provider can increase fees at any time
  without corresponding rights for the customer (e.g., to terminate without
  penalty).
- **Broad limitation of liability with no carveouts:** Liability capped at fees
  paid, but no carveout for the provider's breach of the ACL, IP infringement,
  or data breach.
- **No obligation to perform:** The provider can materially change features or
  discontinue the service without notice or remedy.

**Triaging UCT risk:** If the customer is a small business and the agreement is
on standard form (not negotiated), every one-sided term should be flagged. Flag
YELLOW if terms are imbalanced but arguably protect a legitimate interest. Flag
RED if the clause would almost certainly be void — and the provider won't
negotiate it.

**Key case:** ACCC v Fuji Xerox [2021] FCA 153 — first UCT penalty case. Fuji
Xerox's standard-form small business contracts contained terms allowing
unilateral price increases and automatic renewal without adequate notice. $1.7M
in penalties.

### ACL s64 — Consumer Guarantees Cannot Be Excluded

Section 64 provides that a term of a contract is void to the extent it purports
to exclude, restrict, or modify the application of the consumer guarantees.

**In SaaS agreements, the critical distinction is whether the customer is a
\"consumer\" under the ACL:**

- Acquiring services under $100,000, OR
- Services of a kind ordinarily acquired for personal, domestic, or household
  use

**If the customer is a consumer:** any clause that says the software is
provided \"as-is\", \"without warranty\", or \"all conditions and warranties
are excluded\" is void. This includes:
- Disclaimers of fitness for purpose (s61)
- Disclaimers of due care and skill (s60)
- Clauses requiring the customer to acknowledge they haven't relied on any
  representations (\"entire agreement\" clauses may not save these — see ACL s64)

**If the customer is a business buying business software:** the consumer
guarantees may not apply. But be careful — if staff use the software for
mixed purposes, or if the dollar threshold is under $100K, the ACL can still
bite.

**Triaging s64 risk:** If the customer is or could be a consumer and the
agreement has blanket warranty exclusions, flag RED. The exclusions are void
and the provider's attempt to include them suggests they don't understand
Australian law.

**Key case:** ACCC v Valve Corporation [2017] FCAFC 224 — Valve's Steam
platform had a \"no refunds\" policy. The Full Federal Court held this breached
the consumer guarantees and that s64 rendered Valve's exclusion void. $3M
penalty. Extraterritorial reach — applied to a US company selling to Australian
consumers.

### Privacy Act 1988 — APPs and NDB Scheme

If the SaaS provider handles personal information about the customer's
employees, customers, or users, the Privacy Act applies.

**APP 8 — Cross-border disclosure of personal information:**

- If the provider hosts data offshore, the Australian discloser (the customer)
  remains accountable under APP 8.1.
- The customer must take reasonable steps to ensure the overseas recipient does
  not breach the APPs — unless an exception applies (APP 8.2).
- The SaaS agreement should include contractual provisions requiring the
  provider to comply with the APPs and to notify the customer of any data
  breach.

**NDB Scheme — Notifiable Data Breaches:**

- If the provider suffers a data breach involving personal information that is
  likely to result in serious harm, the provider must notify the OAIC and
  affected individuals.
- Check whether the agreement allocates NDB responsibilities clearly. Does the
  provider commit to notifying the customer within a specified timeframe? The
  statutory requirement is \"as soon as practicable\" — contractual obligations
  for 24–72 hour notification are common but need to be realistic.

**Data sovereignty:**

- Some Australian government customers require data to be hosted in Australia
  only. Some industries (defence, critical infrastructure) have additional
  requirements under the Security of Critical Infrastructure Act 2018 (Cth).
- If the provider hosts in the US, note the CLOUD Act implications — US law
  enforcement can compel production of data held by US companies regardless of
  where the data is stored.

**Triaging APPs/NDB risk:** Flag YELLOW if the agreement is silent on data
breach notification or offshore hosting. Flag RED if the provider refuses to
contractually commit to APP-compliant handling or NDB notification.

### GST — Goods and Services Tax

Software-as-a-service is a taxable supply for GST purposes. Key points:

- **Tax invoices:** The provider must issue a tax invoice compliant with ATO
  requirements for the customer to claim input tax credits. Check whether the
  agreement obliges the provider to issue compliant tax invoices.
- **GST-inclusive vs GST-exclusive pricing:** SaaS pricing to Australian
  businesses is typically quoted GST-exclusive (\"$X + GST\"). Pricing to
  consumers must be GST-inclusive. Verify the agreement's pricing clause is
  clear.
- **Cross-border supplies:** If the provider is overseas and not registered for
  Australian GST, the reverse charge rules may apply — the customer may need
  to self-assess GST. This can be an administrative headache.

### Limitation of Liability

Australian limitation of liability analysis differs from US practice:

- **ACL consumer guarantees carveout:** If the customer could be a consumer,
  any liability cap must exclude liability for breach of the ACL consumer
  guarantees. A cap that purports to limit statutory guarantees is void (s64).
- **Proportionate liability:** Several Australian states (NSW, VIC, QLD, WA,
  TAS, ACT) have proportionate liability legislation for claims involving
  economic loss or property damage. This means the provider's liability may be
  limited to its proportionate share of responsibility — even if the contract
  says \"joint and several\". An indemnity clause that requires the customer to
  indemnify the provider for the provider's own negligence may conflict with
  proportionate liability principles.
- **Uncapped for what?** In Australian SaaS, market practice is typically to
  exclude from the cap: IP infringement, breach of confidentiality, data breach
  (where applicable), and liability under the ACL. A cap that covers everything
  including these is aggressive.

### Intellectual Property

**No work-for-hire doctrine in Australia.** Under Australian law, a contractor
owns the IP they create unless it is assigned in writing. This is a critical
difference from the US.

In the SaaS context:
- **Customisations and professional services:** If the provider builds
  customisations or integrations for the customer, check whether the agreement
  includes a written assignment of IP. An oral agreement or a statement of work
  that doesn't address IP is not enough — the provider may own the
  customisation.
- **Customer data:** The agreement should clarify that the customer retains
  ownership of its data. The provider should have a licence to use the data
  for the purpose of providing the service — and nothing broader.
- **Improvements derived from customer data:** Some SaaS agreements claim
  ownership over improvements, analytics, or derivative works created from the
  customer's data. This can be commercially sensitive — flag for solicitor
  review.

### Data Portability on Exit

When the SaaS relationship ends, the customer needs its data back. The ACL
does not provide a specific data portability right (unlike the GDPR in the EU),
but contractual provisions matter:

- **Format:** Does the agreement specify a usable format (CSV, JSON, SQL dump)
  or merely a \"reasonable\" format? Ambiguity favours the provider.
- **Timeframe:** How long does the provider have to provide the data? How long
  is the data retained after termination before deletion?
- **Cost:** Is there a fee for data extraction? Some providers charge
  professional services rates for export.
- **Transition assistance:** Does the agreement provide for any transition
  assistance, or does the customer need to fend for itself on day 91?

Flag YELLOW if the agreement is silent on data portability. Flag RED if the
provider claims ownership of customer data or imposes unreasonable barriers to
extraction.

### Auto-Renewal and Termination

- **Auto-renewal must be transparent.** Since November 2023, the UCT regime
  targets auto-renewal clauses that are not adequately disclosed. The ACCC
  expects clear, upfront disclosure — not buried in clause 14.7 on page 32.
- **One-sided termination for convenience is a UCT risk.** If the provider can
  terminate on 30 days' notice but the customer cannot terminate early at all
  (or only for uncured material breach), this is an imbalance.
- **Notice periods:** What is \"reasonable\" depends on the contract value and
  the customer's reliance on the service. A 30-day notice period for a
  mission-critical SaaS platform may be unreasonable — flag for solicitor
  review.

## Counterparty Context

**Large provider (Salesforce, Microsoft, AWS):** generally will not negotiate
standard terms. Focus on whether the terms breach Australian statutory
protections. If the agreement says \"as-is\" and the customer is a consumer,
that's a RED — but the practical reality is the provider may not change it for
a small Australian customer.

**Australian SaaS startup:** usually will negotiate. Push back on one-sided
terms, data ownership, and liability caps. The fastest path is often a marked-up
version of their agreement, not your paper.

**Overseas provider with no Australian presence:** s18 ACL and consumer
guarantees still apply if they target Australian customers (Valve Corporation).
Enforcement is harder but the legal risk to the customer is the same — the
agreement terms may simply be void under Australian law without the provider
realising it.

## What This Skill Does Not Do

- It does not provide legal advice. It sorts and surfaces.
- It does not draft a SaaS agreement. If the answer is "use our paper," pull the form.
- It does not make the call on YELLOW items. It surfaces them for a solicitor.
- It does not guarantee that an agreement is compliant with the ACL, the Privacy
  Act, or any other statute. It flags known risks based on standard Australian
  commercial practice.

## Output Format

Use the GREEN / YELLOW / RED format above. Always include:
- The triage classification with colour
- A table of checks for GREEN, specific flagged items for YELLOW, critical issues for RED
- Australian-specific statutory analysis where relevant
- Clear next steps

## Reference

- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act, ACL overview, contract law
- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL detail, consumer guarantees, unfair terms, enforcement
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md` — legal system, regulators, terminology
- Competition and Consumer Act 2010 (Cth) Schedule 2 (ACL): https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/sch2.html
- Privacy Act 1988 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1988108/
- Corporations Act 2001 (Cth) s127 (execution): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/s127.html
- Electronic Transactions Act 1999 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/eta1999256/
- ACCC v TPG Internet [2013] HCA 54: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2013/54.html
- ACCC v Valve Corporation [2017] FCAFC 224: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCAFC/2017/224.html
- ACCC v Fuji Xerox [2021] FCA 153: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/2021/153.html
- Codelfa Construction v State Rail Authority [1982] HCA 24: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1982/24.html
- ACCC: https://www.accc.gov.au
- OAIC: https://www.oaic.gov.au
