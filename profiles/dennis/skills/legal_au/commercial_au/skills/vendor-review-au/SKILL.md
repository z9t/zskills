---
name: vendor-review-au
description: >
  Australian vendor and supply contract review — triage for procurement
  agreements, supplier terms, and service contracts under Australian law.
  Covers PPSR security interests, restraint of trade, IP ownership (no
  work-for-hire), indemnities and proportionate liability, insurance
  requirements, GST, modern slavery reporting, and dispute resolution.
  Use when someone says "vendor review", "supply agreement", "procurement
  contract", "supplier terms", "purchasing agreement", or "can I sign this
  vendor contract".
argument-hint: "[paste or attach vendor/supply agreement]"
---

# Vendor / Supply Contract Review (Australia)

## Purpose

Procurement contracts carry their own risk profile — different from customer
contracts and different from SaaS agreements. A vendor may have registered a
PPSR security interest over assets you thought you owned. A restraint clause
may be drafted so broadly it's unenforceable under Australian common law. An
indemnity may conflict with state proportionate liability legislation. An
overseas vendor may be entirely unfamiliar with Australian GST, modern slavery
reporting, or the Privacy Act.

This skill reviews inbound vendor and supply agreements, surfacing
Australian-specific risks and triaging against the team's playbook.

**Australian context applies throughout.** The Personal Property Securities
Act 2009 (Cth) governs security interests in personal property. Australian
restraint of trade doctrine follows the common law reasonableness test —
narrower than US non-compete enforcement. There is no work-for-hire doctrine
— contractors own IP unless assigned in writing. Proportionate liability
legislation in most states limits recovery to a party's proportionate share
of responsibility.

## Load the Reference

Before reviewing anything, read:

1. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act,
   ACL, contract law, PPSR, key cases
2. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL specifics,
   unfair terms, consumer guarantees
3. The practice profile at `~/.claude/plugins/config/legal_au/commercial/CLAUDE.md`
   → `## Playbook` → `Vendor review positions`

If the practice profile doesn't exist yet, say:

> I need your team's vendor contract playbook before I can review. Run the
> cold-start interview to set it up, or tell me your default positions on:
> - Acceptable governing law and jurisdiction
> - Payment terms tolerance (e.g., 30 days from invoice, payment upfront)
> - Insurance requirements (public liability, professional indemnity,
>   workers compensation — minimum coverage amounts)
> - Indemnity positions (mutual, capped, IP-only, etc.)
> - IP ownership for deliverables (must vendor assign in writing?)
> - Restraint of trade tolerance (non-solicit, non-compete, duration)
> - Any "never accept" terms
>
> I'll record them and apply them consistently from then on.

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> review below identifies commercial risks and potential legal issues under
> Australian law. It does not replace solicitor review for material contracts.
> All vendor agreements that involve significant expenditure, critical supply,
> or unusual risk should be reviewed by a qualified Australian solicitor.
> I cannot be held liable for any loss or damage arising from reliance on
> this review.

## The Review Framework

### Step 1: Identity and Structure

Establish the basics:
- **Who is the vendor?** Australian entity (ACN/ABN) or overseas? If overseas,
  which jurisdiction governs the vendor entity?
- **What is being supplied?** Goods, services, or both? One-off or ongoing?
- **Contract value and term:** Is this a material contract for the business?
  The higher the value and longer the term, the more scrutiny the review needs.
- **Is this a standard form contract?** If yes and the customer is a small
  business (≤100 employees or <$10M turnover), the ACL unfair contract terms
  regime applies.

### Step 2: Commercial Terms

Run through the standard commercial checks:

| Item | Check |
|---|---|
| **Price and payment** | Clear? GST-inclusive or exclusive? Milestone payments or time-based? |
| **Term and renewal** | Fixed term, auto-renewal, or ongoing? Notice periods? |
| **Scope of supply** | Defined clearly? Specifications attached? |
| **Delivery / performance** | Timeframes, acceptance criteria, KPIs, SLAs? |
| **Warranties** | What does the vendor warrant? Are there exclusions? |
| **Termination** | For cause, for convenience, or both? Is termination balanced? |

### Step 3: Australian-Specific Checks

These checks are jurisdiction-specific.

## Australian-Specific Checks — In Detail

### PPSR — Personal Property Securities Register

The Personal Property Securities Act 2009 (Cth) (PPSA) created a single national
register for security interests in personal property. It replaced over 70 state
and federal registers.

**Why it matters in vendor contracts:**

- **Check if the vendor has registered a security interest over your assets.**
  Retention of title (Romalpa) clauses are common in supply contracts — the
  vendor retains ownership of goods until payment. Under the PPSA, this is a
  security interest that must be registered on the PPSR to be enforceable
  against third parties (including a liquidator if your business becomes
  insolvent).
- **Check if your business needs to register a security interest.** If you're
  supplying goods on credit or consigning stock to a customer, you must
  register your interest on the PPSR to protect it.
- **PMSI — Purchase Money Security Interest.** If the vendor supplies goods on
  credit and registers a PMSI, they have \"super-priority\" over other secured
  creditors. This is powerful — the vendor can repossess goods ahead of a
  bank with a general security agreement.
- **Due diligence before buying assets:** If your business is acquiring assets
  from a vendor (not just services), search the PPSR to check for existing
  security interests. Buying assets subject to an unregistered security
  interest can mean the secured party takes them from you.

**Triaging PPSR risk:** If the vendor contract includes a retention of title
clause, ask whether the vendor has registered on the PPSR. If they haven't,
the clause may be ineffective against a liquidator. This is a YELLOW — flag
for solicitor review.

**PPS Register search:** https://www.ppsr.gov.au

### Restraint of Trade

Australian courts take a narrower view of restraints than US courts. The
common law test is reasonableness: a restraint is only enforceable to the
extent it is reasonably necessary to protect a legitimate business interest.

**Key principles:**

- **Reasonableness is assessed at the time the contract was entered into,** not
  at the time of enforcement. The court considers scope, geography, and
  duration.
- **All three dimensions must be reasonable.** A restraint that is reasonable
  in duration (6 months) but unreasonable in geography (\"all of Australia\"
  for a vendor that only operates in one state) may be struck down entirely.
- **Cascading clauses are common Australian drafting.** A clause may provide:
  \"The restraint applies for 12 months. If that is unreasonable, 6 months.
  If that is unreasonable, 3 months.\" This technique is designed to survive
  a reasonableness challenge — the court can sever the unreasonable scope and
  enforce the reasonable remainder.
- **Non-competes are harder to enforce than non-solicits.** A restraint that
  prevents the vendor from doing business with anyone in a particular industry
  is broader than a restraint that only prevents soliciting the customer's
  specific clients or employees. Non-competes in vendor contracts should be
  scrutinised carefully.
- **Non-solicitation of employees:** preventing a vendor from poaching the
  customer's staff is generally enforceable if the scope and duration are
  reasonable. Preventing the vendor from hiring any employee who responds to
  a general advertisement is usually overbroad.

**Triaging restraint risk:** If the restraint is broad (all of Australia,
indefinite, non-compete with no cascading clause), flag YELLOW for solicitor
review. If the restraint is so overbroad it's almost certainly unenforceable
and the vendor insists on it, flag RED — but note that the vendor may not be
able to enforce it in court, and they may accept a cascading redraft.

**Key cases:**
- Nordenfelt v Maxim Nordenfelt Guns [1894] AC 535 — foundational UK authority
  applied in Australia. Restraints must be reasonable.
- Butt v Long (1953) 88 CLR 476 — restraint must be reasonable at the time of
  the contract.

### IP Ownership — No Work-for-Hire

**This is one of the most misunderstood differences between Australian and US
law.** Under Australian law, there is no \"work made for hire\" doctrine.

**The default rule:** a contractor owns the intellectual property they create,
even if you paid them to create it, unless there is a written assignment.

**In vendor contracts, this means:**

- If a vendor creates deliverables (software code, designs, reports, content,
  specifications), the contract MUST include a written assignment of IP. A
  clause that says \"IP vests in the customer\" or \"the vendor assigns all
  IP\" — if clearly drafted — is effective.
- **Beware of licence-only clauses.** Some contracts grant the customer a
  licence to use the deliverables but do not assign ownership. This may be
  acceptable for off-the-shelf products but is problematic for custom
  deliverables the customer paid to develop.
- **Moral rights:** Under the Copyright Act 1968 (Cth), individual creators
  have moral rights (attribution, integrity, false attribution). A vendor
  contract should include a moral rights consent — the creator consents to
  the customer using the work without attribution and modifying it as needed.
  Moral rights cannot be assigned, only consented to.
- **Background IP:** The vendor will bring pre-existing IP (\"background IP\")
  to the engagement. The contract should clarify that background IP remains
  the vendor's, but the customer gets a licence to use it as needed for the
  deliverables.
- **Employee vs contractor distinction:** If the vendor's workers are
  employees of the vendor (not subcontractors), the vendor's employer IP
  ownership should flow through. But check — if the vendor engages
  subcontractors to create deliverables, the subcontractors own the IP unless
  there's an assignment chain from subcontractor → vendor → customer.

**Triaging IP risk:** If the contract is silent on IP ownership and the vendor
is creating custom deliverables, flag RED. The customer is paying for something
it may not own. Flag YELLOW if IP is addressed but ambiguous — e.g., \"the
parties will negotiate IP ownership in good faith.\"

### Indemnities and Proportionate Liability

Indemnity clauses in Australian vendor contracts must be read against the
background of proportionate liability legislation.

**Proportionate liability:** Most Australian states (NSW, VIC, QLD, WA, TAS,
ACT) have enacted proportionate liability legislation for claims involving
economic loss or property damage arising from a failure to take reasonable
care. Under these regimes:

- A defendant is only liable for its proportionate share of the loss — not
  jointly and severally liable for the whole loss.
- This applies regardless of what the contract says, for claims that fall
  within the scope of the legislation.

**Indemnity clauses that conflict with proportionate liability:**

- An indemnity that requires the vendor to indemnify the customer for \"all
  loss\" including loss caused by the customer's own negligence may be
  inconsistent with proportionate liability. The court may reduce the
  indemnity to the vendor's proportionate share.
- Similarly, an indemnity that requires the customer to indemnify the vendor
  for the vendor's own negligence is aggressive and should be pushed back.

**Common indemnities in vendor contracts:**

| Indemnity | Market Position |
|---|---|
| IP infringement | Standard — vendor should indemnify for IP claims arising from the deliverables |
| Personal injury / property damage | Standard — each party indemnifies the other for its own negligence |
| Third-party claims | Variable — check scope. Should not include the vendor's own breach |
| Data breach | Increasingly common — vendor indemnifies for data breach caused by vendor's failure |
| Tax / GST | Standard — each party responsible for its own tax obligations |

**Triaging indemnity risk:** Flag YELLOW if indemnities are one-sided (vendor
gives none, customer gives all) or if an indemnity appears to conflict with
proportionate liability. Flag RED if the customer is asked to indemnify the
vendor for the vendor's own negligence or wilful misconduct.

### Insurance Requirements

Australian vendor contracts typically require the vendor to maintain specific
insurance policies. Standard requirements:

- **Public liability insurance:** Usually $10M–$20M. Covers personal injury
  and property damage to third parties.
- **Professional indemnity insurance:** For vendors providing professional
  services (consulting, engineering, IT). Typically $2M–$10M per claim.
  Important: professional indemnity policies in Australia are \"claims made\"
  — they cover claims made during the policy period, not claims arising from
  incidents during the policy period. The contract should require the vendor
  to maintain run-off cover for a period after the engagement ends (usually
  7 years).
- **Workers compensation:** Required by law in all Australian states. If the
  vendor has employees working on the customer's site, the vendor must have
  workers compensation insurance covering those employees.
- **Cyber insurance:** Increasingly common for IT vendors. Covers data breach
  response costs, notification, and liability.

**Triaging insurance risk:** Check whether the required coverage levels are
appropriate for the contract value and risk. A $1M professional indemnity
requirement for a $5M IT implementation is inadequate. Flag YELLOW if insurance
requirements are missing or obviously insufficient.

### Termination and Reasonable Notice

**Termination for cause:** Standard — material breach not remedied within a
specified period (typically 10–30 business days), insolvency event.

**Termination for convenience:** One-sided termination for convenience (vendor
can terminate, customer cannot) is a UCT risk if the customer is a small
business. Check balance.

**Reasonable notice for ongoing contracts:** If the contract has no fixed term
and no express notice period, the common law implies a duty to give reasonable
notice. What's \"reasonable\" depends on:
- The contract value and duration of the relationship
- The customer's reliance on the vendor's supply
- The time needed to find an alternative supplier
- Industry practice

A notice period that seems reasonable for a $10K/year supplier (30 days) may
be unreasonable for a sole-source component supplier the business depends on
(3–6 months).

**Triaging termination risk:** Flag YELLOW if termination is one-sided or if
notice periods appear inadequate given the customer's reliance on the vendor.

### Dispute Resolution

Australian commercial contracts commonly include escalating dispute resolution
clauses:

1. **Negotiation:** Senior representatives of each party meet to resolve the
   dispute within a specified period (typically 10–20 business days).
2. **Mediation:** If negotiation fails, the parties refer the dispute to a
   mediator (commonly through the Australian Disputes Centre or a state law
   society mediation scheme). Mediation is non-binding.
3. **Expert determination:** For technical disputes (e.g., whether software
   meets specifications), an independent expert makes a binding determination.
4. **Arbitration or litigation:** If mediation fails, the parties proceed to
   arbitration or litigation. Arbitration is private and the award is binding;
   litigation is public and subject to appeal.

**Why mediation before litigation matters in Australia:**

- Australian courts expect parties to attempt alternative dispute resolution
  before commencing proceedings. A party that unreasonably refuses mediation
  may face adverse costs consequences — even if they win at trial.
- Mediation is inexpensive (typically $2K–$5K per party for a half-day) and
  has a high settlement rate.
- The contract should name a mediation provider or appointing body (e.g.,
  President of the Law Society of NSW). \"The parties will mediate\" without
  detail is difficult to enforce.

**Triaging dispute resolution risk:** Flag YELLOW if the agreement skips
mediation entirely and goes straight to litigation (unusual in Australia).
Flag YELLOW if arbitration is specified but the governing rules aren't clear.

### GST — Tax Invoices and Input Tax Credits

GST at 10% applies to most supplies of goods and services in Australia.

**Key points for vendor contracts:**

- **Tax invoices:** The vendor must provide a tax invoice that meets ATO
  requirements for the customer to claim input tax credits. The contract
  should oblige the vendor to issue compliant tax invoices.
- **GST registration:** Check whether the vendor is registered for GST. If the
  vendor is not registered (e.g., an overseas vendor with no Australian
  presence), GST may not be added to the price — but the customer's input tax
  credit position may also be affected.
- **Cross-border supplies:** If the vendor is overseas and the supply is
  \"imported services,\" the reverse charge rules may apply — the customer
  self-assesses GST. This creates administrative burden and potential cash
  flow issues.
- **GST clause:** Every properly drafted Australian vendor contract should have
  a GST clause confirming that amounts are GST-exclusive (or GST-inclusive)
  and that the vendor will issue tax invoices.

**Triaging GST risk:** Flag YELLOW if the contract is silent on GST or if the
vendor is overseas and GST treatment is unclear.

### Modern Slavery Reporting

The Modern Slavery Act 2018 (Cth) requires entities with annual consolidated
revenue of $100M or more to report annually on modern slavery risks in their
operations and supply chains.

**In vendor contracts:**

- If your business is required to report under the Modern Slavery Act, you
  may need to assess modern slavery risks in the vendor's operations and supply
  chain.
- Modern slavery clauses in vendor contracts are increasingly common: the
  vendor warrants compliance with the Modern Slavery Act and agrees to provide
  information for the customer's modern slavery statement.
- Even if your business is below the $100M threshold, if you supply to a
  larger entity that reports, they may require you to include modern slavery
  provisions in your downstream vendor contracts.

**Triaging modern slavery risk:** Flag YELLOW if the contract is silent on
modern slavery and your business reports under the Act (or supplies to a
reporting entity). This is not a RED — it's a commercial enhancement, not
usually a deal-breaker.

## Output Format

```markdown
## Vendor Contract Review: [Vendor Name]

**Contract:** [title and date]
**Supplier:** [name, ACN/ABN, jurisdiction]
**Subject Matter:** [goods / services / both]
**Value:** [$AUD, if known]

### Executive Summary
[2–3 sentence summary of the deal and overall risk assessment]

### Commercial Terms
| Item | Term | Notes |
|---|---|---|
| Price & Payment | [terms] | [notes] |
| Term & Renewal | [terms] | [notes] |
| Scope | [summary] | [notes] |
| Warranties | [summary] | [notes] |
| Termination | [summary] | [notes] |

### Australian-Specific Review

#### PPSR
[Analysis of security interests, retention of title, PMSI]

#### Restraint of Trade
[Analysis of non-compete, non-solicit, cascading clauses]

#### IP Ownership
[Analysis of assignment, licensing, background IP, moral rights]

#### Indemnities
[Analysis of scope, one-sidedness, proportionate liability interaction]

#### Insurance
[Analysis of required policies, coverage adequacy]

#### GST
[Analysis of tax invoices, registration, cross-border issues]

#### Modern Slavery
[Analysis of reporting obligations, contractual provisions]

#### Dispute Resolution
[Analysis of escalation, mediation, governing law]

### Items Requiring Attention
[Numbered list of specific concerns with clause references, risk ratings,
 and suggested responses]

### Next Steps
[Drafting recommendations, negotiation strategy, or escalation instruction]
```

## What This Skill Does Not Do

- It does not provide legal advice. It reviews and surfaces commercial and legal
  risks for solicitor attention.
- It does not conduct PPSR searches — it flags when a search is needed.
- It does not draft vendor agreements. If the answer is \"use our paper,\" pull
  the form.
- It does not assess the commercial merit of the deal — only the risk profile
  of the contract terms.
- It does not guarantee that a restraint clause is enforceable. Australian
  restraint of trade law is fact-specific and ultimately a matter for a court.

## Reference

- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act, ACL, contract law, PPSR
- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL detail, consumer guarantees, unfair terms
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md` — legal system, regulators
- Personal Property Securities Act 2009 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ppsa2009311/
- Competition and Consumer Act 2010 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/
- Modern Slavery Act 2018 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/msa2018164/
- Copyright Act 1968 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- Nordenfelt v Maxim Nordenfelt Guns [1894] AC 535
- PPS Register: https://www.ppsr.gov.au
- Australian Disputes Centre: https://www.disputescentre.com.au
