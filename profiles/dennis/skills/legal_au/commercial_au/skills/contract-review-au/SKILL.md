---
name: contract-review-au
description: >
  General Australian contract review — GREEN / YELLOW / RED triage for any
  commercial agreement under Australian law. Covers execution formalities
  (s127 Corporations Act), electronic signatures (ET Act 1999), stamp duty
  (state-based), GST, limitation of liability and proportionate liability,
  force majeure, dispute resolution, and governing law. Use when someone says
  "contract review", "check this agreement", "commercial contract", "review
  this contract", or any general contract review request not covered by a
  more specific skill (NDA, SaaS, vendor).
argument-hint: "[paste or attach commercial agreement]"
---

# General Contract Review (Australia)

## Purpose

Every Australian business signs contracts — but many don't know whether
they've been executed properly, whether stamp duty applies, or whether the
limitation of liability clause works the way they think it does. This skill
reviews any commercial agreement against Australian statutory requirements
and common law principles, triaging issues into GREEN (route to signature),
YELLOW (solicitor review needed), and RED (stop — escalate).

**This is the general-purpose contract review skill.** For NDAs, use
`nda-review-au`. For SaaS/MSA agreements, use `saas-review-au`. For vendor
and supply contracts, use `vendor-review-au`.

**Australian context applies throughout.** The Corporations Act 2001 (Cth)
governs company execution. The Electronic Transactions Act 1999 (Cth)
validates electronic signatures. Stamp duty is state-based and applies to
more than just real property. The common law of contract follows UK authority
as adapted by the High Court of Australia. Proportionate liability legislation
in most states limits recovery for economic loss claims. Costs follow the
event in litigation — loser pays.

## Load the Reference

Before reviewing anything, read:

1. `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act,
   ACL, contract law, PPSR, key cases, foreign investment
2. `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL specifics,
   unfair terms, consumer guarantees where relevant
3. The practice profile at `~/.claude/plugins/config/legal_au/commercial/CLAUDE.md`
   → `## Playbook` → `Contract review positions`

If the practice profile doesn't exist yet, say:

> I need your team's contract review playbook before I can triage. Run the
> cold-start interview to set it up, or tell me your default positions on:
> - Preferred governing law and jurisdiction (NSW / Victoria / flexible)
> - Execution requirements (s127(1) — two directors, or one director +
>   one secretary; s127(1)(c) — sole director/secretary; electronic
>   signatures accepted?)
> - Liability cap tolerance (and what should be uncapped)
> - Indemnity positions
> - Force majeure scope
> - Any "never accept" terms
>
> I'll record them and apply them consistently from then on.

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> review below identifies commercial risks and potential legal issues under
> Australian law. It does not replace solicitor review for material contracts.
> All agreements that involve significant expenditure, critical obligations,
> or unusual risk should be reviewed by a qualified Australian solicitor.
> I cannot be held liable for any loss or damage arising from reliance on
> this review.

## The Triage

Classify the contract into three buckets:

### GREEN — Route to Signature

The contract satisfies every position in the team's playbook. No term triggers
a RED flag. No Australian statutory issue is apparent. GREEN is the only path
to signature without solicitor review.

**GREEN requires a configured playbook.** Do not issue GREEN against defaults.
YELLOW is the right call when positions are missing — it surfaces to a human.

**Output:**

```markdown
## Contract Review: [Counterparty / Agreement Title]

GREEN — route to signature

### Executive Summary
No red flags identified under the playbook or Australian law. Route for signature.

| Check | Status | Notes |
|---|---|---|
| Parties | [identified, ACN/ABN verified] | |
| Governing law | [NSW / Vic / etc.] | Matches profile |
| Execution | [s127 / electronic / wet ink] | Compliant |
| Liability cap | [$X or Xx fees] | Within tolerance |
| Indemnities | [scope] | Acceptable |
| Force majeure | [scope] | Standard |
| Dispute resolution | [escalation path] | Reasonable |
| GST | Addressed | Compliant |
| Stamp duty | Not applicable / [details] | |

**Next step:** Route for signature.
```

### YELLOW — Solicitor Review Needed

One or more terms deviate from the playbook but are not categorical
deal-breakers, OR a term appears the playbook doesn't address, OR an
Australian-specific issue needs solicitor assessment.

**Output:**

```markdown
## Contract Review: [Counterparty / Agreement Title]

YELLOW — solicitor review

### Items for Review

**1. [Issue]** — Clause [X]
   What: [one line]
   Why flagged: [which playbook position, or "playbook silent", or statutory concern]
   **Risk:** [🔴/🟠/🟡/🟢]  **Biz impact:** [details]
   Suggested resolution: [accept / push back / our paper]

### Everything Else Passes

| Check | Status |
|---|---|
| [checks that passed] | ✓ |

**Next step:** Discuss flagged items with [GC / solicitor], then route.
```

### RED — Stop, Talk to a Solicitor First

The contract hits a "never accept" position, has a fundamental structural
problem, or creates statutory exposure the business should not accept.

**Output:**

```markdown
## Contract Review: [Counterparty / Agreement Title]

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

These checks fire on every general contract review. They are
jurisdiction-specific.

### Execution Formalities — s127 Corporations Act

The execution of contracts by Australian companies is governed by s127 of the
Corporations Act 2001 (Cth).

**s127(1) — Execution without a common seal:**

A company may execute a document if it is signed by:
- Two directors of the company; OR
- A director and a company secretary; OR
- For a proprietary company with a sole director who is also the sole
  secretary — that director alone (s127(1)(c)).

**s127(2) — Execution with a common seal:**

A company with a common seal may execute by fixing the seal and having it
witnessed by the same combinations as above. Common seals are increasingly
rare in Australian practice — most companies execute under s127(1).

**Key practical points:**

- **Check the signing clause.** Many contracts have a boilerplate execution
  block that says \"Signed by [Company] in accordance with s127\". It should
  identify the signatories by name and role.
- **Sole director companies:** Section 127(1)(c) applies only to proprietary
  companies (Pty Ltd) where the sole director is also the sole company
  secretary. It does not apply to public companies or to Pty Ltd companies
  with multiple directors. The sole director must be named as both director
  and secretary in the ASIC register.
- **Assumptions under s129:** A person dealing with a company is entitled to
  assume that the company's constitution and the Corporations Act have been
  complied with (s129). This means if a document appears to be properly
  signed under s127, the counterparty can generally rely on it — but this
  doesn't help if the signing is facially non-compliant from the start.
- **Deeds vs agreements:** Deeds require additional formalities — they must
  be expressed to be executed as a deed and must be \"delivered\". The
  execution clause should say \"Executed as a deed\". Deeds generally have
  a longer limitation period (12 years in most states, vs 6 years for
  contracts).

**Triaging execution risk:** Flag YELLOW if the execution clause is ambiguous
about which officers are signing or if there's doubt about whether a sole
director can sign alone. Flag RED if the counterparty is a company and the
signing is facially non-compliant with s127 (e.g., one director signing for
a multi-director company without the secretary).

### Electronic Signatures — Electronic Transactions Act 1999

Electronic signatures are valid in Australia under the Electronic Transactions
Act 1999 (Cth) and equivalent state legislation.

**Key principles:**

- **General rule:** A transaction is not invalid simply because it was
  conducted electronically. An electronic signature satisfies a legal
  requirement for a signature if:
  - The method identifies the person and indicates their intention; and
  - The method is as reliable as appropriate, or is proven in fact to have
    fulfilled those functions.
- **DocuSign, Adobe Sign, and similar platforms** are widely used and accepted
  in Australian commercial practice.
- **Wet ink exceptions:** Some transactions still commonly require wet ink
  signatures:
  - Real property transfers and mortgages (though electronic conveyancing
    through PEXA is now the norm in most states)
  - Certain government contracts (check the specific agency's requirements)
  - Guarantees (some banks still require wet ink for personal guarantees,
    though this is changing)
  - Deeds in some contexts (although the ET Act generally applies to deeds,
    some cautious practitioners still prefer wet ink)

**Triaging electronic signature risk:** Note the execution method. If the
counterparty requires wet ink for a straightforward commercial contract,
that's unusual but not problematic — just flag it. If the contract specifies a
particular e-signature platform the business doesn't use, flag as YELLOW for
logistics.

### Stamp Duty — State-Based and Still Relevant

Stamp duty is a state tax on certain transactions. It is not just a property
tax — it applies to various commercial transactions depending on the state.

**Transactions that may attract stamp duty:**

| Transaction Type | States Where Duty May Apply |
|---|---|
| Transfer of real property | All states |
| Transfer of shares in a private company | NSW, VIC, WA, SA, TAS, ACT (QLD abolished share transfer duty) |
| Trust declarations | All states (varies) |
| Asset sale agreements (business assets) | NSW, VIC (may be dutiable if transferring \"business assets\" including goodwill, IP, licences) |
| Insurance policies | All states (general insurance duty) |
| Motor vehicle transfers | All states |

**Key practical points:**

- **Asset sales can attract duty.** In NSW, a sale of business assets including
  goodwill, IP, and licences may be dutiable as a \"transfer of business
  assets\" under the Duties Act 1997 (NSW). Other states have similar
  provisions. This is often overlooked.
- **Share sales can attract duty.** If the target company is private and holds
  significant Australian real property or assets, share transfer duty may
  apply. Check the state revenue office website for thresholds.
- **Duty is payable by the transferee** (buyer), not the transferor (seller) —
  generally. But the contract should specify who bears the duty.
- **Time limits for stamping:** Vary by state. NSW requires stamping within
  3 months of the date of the instrument. Late stamping attracts penalties
  and interest.
- **Electronic dutiable transactions:** In some states, electronic transactions
  must still be stamped. Electronic execution does not exempt the transaction
  from duty.

**Triaging stamp duty risk:** If the contract involves a transfer of shares,
business assets, or real property, flag YELLOW with a note that stamp duty
may apply and the state revenue office should be consulted. Do not attempt
to calculate the duty — the exact amount depends on the specific state
legislation and transaction structure.

**State revenue offices:**
- NSW: https://www.revenue.nsw.gov.au
- VIC: https://www.sro.vic.gov.au
- QLD: https://www.qld.gov.au/business/taxes/state
- WA: https://www.osr.wa.gov.au

### GST — More Than Just a Pricing Line

Every Australian commercial contract should have a GST clause.

**Essential elements of a GST clause:**

1. **GST treatment:** Are amounts expressed as GST-inclusive or GST-exclusive?
   If silent, the default assumption is GST-inclusive under the A New Tax
   System (Goods and Services Tax) Act 1999 (Cth) — which may not be what the
   parties intended.
2. **Tax invoices:** The supplier must issue a tax invoice meeting ATO
   requirements for the recipient to claim input tax credits. The contract
   should oblige the supplier to do so.
3. **Going concern exemption:** If the contract is for the sale of a business
   as a going concern, the supply may be GST-free. This requires specific
   conditions: the business must be sold as a going concern, the parties
   must agree in writing it's a going concern, and the supplier must carry
   on the business until the day of supply. The contract should state
   explicitly that the parties intend the going concern exemption to apply.
4. **Margin scheme:** For sales of real property, the seller may apply the
   margin scheme to calculate GST on the margin (sale price minus purchase
   price) rather than the full sale price. This requires agreement in writing.
5. **Cross-border supplies:** If the supplier is not an Australian resident
   and not registered for GST, the reverse charge rules may require the
   Australian recipient to self-assess GST. The contract should address this.

**Triaging GST risk:** Flag YELLOW if the contract is silent on GST or if the
GST clause is ambiguous about whether prices are GST-inclusive or exclusive.
Flag YELLOW if the contract involves a going concern sale or a cross-border
supply and the GST treatment is not specifically addressed.

### Limitation of Liability and Proportionate Liability

**Limitation of liability caps** are standard in Australian commercial
contracts. But several Australian-specific factors affect their operation.

**Proportionate liability legislation:**

Most Australian states (NSW, VIC, QLD, WA, TAS, ACT) have enacted
proportionate liability legislation for claims involving economic loss or
property damage arising from a failure to take reasonable care. The key
effect:

- A defendant is only liable for its proportionate share of the loss, not
  jointly and severally liable for the whole loss.
- This applies regardless of contractual provisions — but only to claims
  within the scope of the legislation (primarily negligence claims for
  economic loss).

**Implications for limitation of liability clauses:**

- A clause that says \"Party A's total liability is capped at $X\" interacts
  with proportionate liability. If Party A is only 30% responsible for a
  $500K loss, its proportionate share is $150K. If the cap is $200K, the cap
  doesn't bite in this scenario. The cap matters where Party A's proportionate
  share exceeds the cap.
- Joint and several liability clauses may be overridden by proportionate
  liability legislation for claims within its scope.
- **Carveouts from the cap:** Market practice in Australia is to exclude from
  the liability cap:
  - Fraud or wilful misconduct
  - Death or personal injury
  - Breach of intellectual property rights
  - Breach of confidentiality
  - Breach of the Australian Consumer Law (where applicable)
  - Liability under an indemnity (if indemnities are uncapped)

**Indemnities and proportionate liability:**

An indemnity that requires one party to indemnify the other for \"all loss\"
(including loss caused by the indemnified party's own negligence) may be
reduced by proportionate liability legislation. If Party A's negligence
contributed 70% to the loss, Party B's indemnity for \"all loss\" may be
reduced to 30%.

**Triaging liability risk:** Flag YELLOW if the cap is unusually low relative
to the contract value (e.g., capped at fees paid for a contract where
consequential loss could be 10x fees). Flag YELLOW if there are no carveouts
from the cap. Flag YELLOW if indemnities are one-sided. Flag RED if the
contract includes a joint and several liability clause that purports to
override proportionate liability for statutory claims.

### Force Majeure

Force majeure clauses are standard in Australian commercial contracts, but
they must be read against the common law doctrine of frustration.

**Common law frustration** (Codelfa Construction v State Rail Authority [1982]
HCA 24) is narrow:

- A contract is frustrated when an unforeseen event makes performance
  radically different from what the parties contemplated.
- Mere hardship, inconvenience, or increased cost is not enough.
- Frustration terminates the contract automatically — the parties cannot
  suspend and resume.
- The consequences of frustration are governed by statute (Frustrated
  Contracts Act in NSW, VIC, SA; common law in other states).

**Contractual force majeure is broader than common law frustration** — and
that's the point. A well-drafted force majeure clause covers events the
common law wouldn't.

**What to look for in an Australian force majeure clause:**

1. **Defined events:** Should include fire, flood, earthquake, pandemic,
   war, terrorism, strike, government action, supply chain disruption.
   \"Pandemic\" was often missing before 2020 — check it's included.
2. **Effect:** Does the clause suspend performance, extend time, or allow
   termination? A clause that only suspends without a termination right
   can trap the parties in a contract that can never be performed.
3. **Notice:** The affected party must give notice promptly. Check the
   timeframe — 48 hours may be too short for some events.
4. **Mitigation:** The affected party should be required to use reasonable
   endeavours to overcome the force majeure event.
5. **Consequences of prolonged FM:** If the force majeure event continues
   for more than a specified period (commonly 30–90 days), either party
   should be able to terminate for convenience.

**Triaging force majeure risk:** Flag YELLOW if the clause is narrow and
missing standard events (pandemic, government action). Flag YELLOW if there's
no longstop termination right for prolonged FM events. Flag RED if the clause
is so narrow it's arguably narrower than the common law — a party would be
better off without it.

### Dispute Resolution

Australian commercial contracts typically include escalating dispute resolution
mechanisms. See the detailed analysis in `vendor-review-au` for the full
framework. Key additional points for general contracts:

- **Expert determination vs arbitration:** Expert determination is faster and
  cheaper but the expert is not bound by the rules of evidence and their
  decision is only challengeable for fraud or manifest error. Arbitration is
  more formal, governed by the Commercial Arbitration Act in each state
  (based on the UNCITRAL Model Law), and the award is binding with limited
  appeal rights.
- **Costs follow the event:** In Australian litigation, the general rule is
  that costs follow the event — the loser pays the winner's costs (on a
  party-party basis, typically ~60–70% of actual costs). This is a massive
  difference from the US and changes the risk calculus of every dispute
  resolution clause. A party with a weak case faces not just losing but
  paying both sides' costs.
- **Exclusive vs non-exclusive jurisdiction:** Exclusive jurisdiction means
  disputes can only be heard in the nominated court. Non-exclusive means
  the nominated court has jurisdiction but the parties can also sue elsewhere.
- **Service of process:** If the counterparty is overseas, check whether there
  is an agent for service in Australia. Without one, serving originating
  process is more complex (Hague Service Convention).

### Governing Law

**Standard Australian position:** The governing law should be the law of an
Australian state, usually New South Wales or Victoria. These are the two
major commercial jurisdictions with well-developed commercial law.

**Foreign governing law in an all-Australian deal is unusual.** If the
counterparty is an Australian entity and the contract is performed in
Australia, foreign governing law (Delaware, New York, English) is a red flag.
The counterparty may be using a template from an overseas parent — but if
they won't change it, ask why and escalate to a solicitor.

**Governing law vs jurisdiction:** The governing law is the substantive law
applied to interpret the contract. The jurisdiction is the court where
disputes are heard. It's possible (but unusual) to have NSW governing law
and Victorian courts as the dispute forum. In practice, governing law and
exclusive jurisdiction should match.

**Triaging governing law risk:** Flag YELLOW if the governing law is a state
the business doesn't know or accept. Flag RED if foreign governing law is
proposed for an all-Australian deal and the counterparty won't explain why.

## Counterparty Context

**Large counterparty (ASX 200, government, multinational):** generally won't
negotiate boilerplate. Focus on material commercial terms and anything that
breaches a statutory protection. Don't redline every clause — pick battles.

**Small business / startup:** usually will negotiate. Educate them on
Australian requirements if needed — they may be using a US template and not
realise the differences.

**Government:** Commonwealth and state government contracts have unique
requirements (probity, FOI, ministerial approval, GST treatment). Don't strip
these out without understanding the procurement framework.

**Overseas counterparty:** Australian statutory protections still apply if the
contract is performed in Australia or targeted at Australian parties. Be
prepared to explain Australian requirements (GST, ACL, Privacy Act) to a
counterparty that may never have heard of them.

## What This Skill Does Not Do

- It does not provide legal advice. It reviews and surfaces risks for solicitor
  attention.
- It does not draft contracts. If the answer is \"use our paper,\" pull the form.
- It does not calculate stamp duty or GST. It flags when professional advice is
  needed.
- It does not conduct PPSR, ASIC, or other searches. It flags when searches are
  needed.
- It does not make the call on YELLOW items. It surfaces them for a solicitor.
- It does not guarantee that a contract is enforceable, that a limitation of
  liability clause will hold up in court, or that a force majeure clause covers
  a specific event. These are matters for a solicitor and ultimately a court.

## Output Format

Use the GREEN / YELLOW / RED format above. Always include:
- The triage classification with colour
- A table of checks for GREEN, specific flagged items for YELLOW, critical
  issues for RED
- Australian-specific statutory and common law analysis where relevant
- Clear next steps

For YELLOW and RED reviews, include specific clause references, risk ratings
(🔴/🟠/🟡/🟢), business impact analysis, and suggested resolutions.

## Reference

- `/Users/max/Code/vibelaw/au/reference/BUSINESS_COMMERCIAL.md` — Corps Act, ACL, contract law, PPSR, key cases
- `/Users/max/Code/vibelaw/au/reference/CONSUMER_LAW.md` — ACL specifics, unfair terms, consumer guarantees
- `/Users/max/Code/vibelaw/au/reference/AUSTRALIAN_LEGAL_REFERENCE.md` — legal system, regulators, terminology
- Corporations Act 2001 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/
- Corporations Act 2001 (Cth) s127 (execution): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/s127.html
- Corporations Act 2001 (Cth) s129 (assumptions): https://www.austlii.edu.au/au/legis/cth/consol_act/ca2001172/s129.html
- Electronic Transactions Act 1999 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/eta1999256/
- Competition and Consumer Act 2010 (Cth) Schedule 2 (ACL): https://www.austlii.edu.au/au/legis/cth/consol_act/caca2010265/sch2.html
- A New Tax System (Goods and Services Tax) Act 1999 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/antsasta1999402/
- Codelfa Construction v State Rail Authority [1982] HCA 24: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1982/24.html
- Toll (FGCT) v Alphapharm [2004] HCA 52: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2004/52.html
- Waltons Stores v Maher [1988] HCA 7: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1988/7.html
- Andrews v ANZ [2012] HCA 30: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2012/30.html
- Commercial Bank of Australia v Amadio [1983] HCA 14: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1983/14.html
- NSW Revenue: https://www.revenue.nsw.gov.au
- VIC SRO: https://www.sro.vic.gov.au
- ASIC: https://www.asic.gov.au
- ACCC: https://www.accc.gov.au
