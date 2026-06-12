---
name: matter-intake-au
description: >
  New Australian litigation matter setup and triage. Covers court hierarchy
  selection (FCA vs Supreme vs District vs Magistrates vs NCAT/VCAT — which
  court for which claim), limitation period checks by state and cause of
  action, costs exposure estimates under the loser-pays rule with Calderbank
  strategy, jurisdiction analysis (federal vs state, cross-border),
  proper parties (ABN/ACN, capacity, joinder), preliminary merits assessment
  (cause of action, remedies, prospects), urgency checks, evidence
  preservation obligations, conflicts check, and retainer requirements under
  the Legal Profession Uniform Law. Outputs a structured matter assessment
  with a go/no-go recommendation. Use when a potential new matter walks in
  the door — "new matter", "should we sue", "intake this dispute",
  "limitation period check".
argument-hint: "[describe the matter — who, what happened, when, how much, and any deadlines you know about]"
---

# Matter Intake — Australian Litigation

## Purpose

This skill is the first stop for any new litigation matter in Australia. It
systematically walks through the decisions that determine whether a matter
should proceed, where it should be filed, and what it will cost. Australian
litigation is uniquely shaped by the loser-pays costs rule, state-by-state
limitation periods, and a complex federal/state court hierarchy. Getting these
decisions right at intake prevents catastrophic mistakes later — filing in
the wrong court, missing a limitation period, or underestimating adverse costs
exposure can turn a strong claim into a professional negligence claim against
the solicitor.

This skill produces a structured Matter Assessment with a clear go/no-go
recommendation. It does not replace a solicitor's independent judgment. It
surfaces the questions that must be answered before proceedings are commenced.

## Load the Reference

Before conducting any intake assessment, read:

1. `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md` — court
   hierarchy, costs rules, limitation periods, LPP, discovery, key cases
2. The practice profile at `~/.claude/plugins/config/legal_au/litigation/CLAUDE.md`
   → `## Playbook` → `Matter intake criteria`

If the practice profile doesn't exist yet, say:

> I need your litigation practice parameters before I can triage new matters.
> Run the litigation cold-start interview to set it up, or tell me your
> default positions on:
> - Minimum claim value you'll accept (in each jurisdiction)
> - Maximum acceptable adverse costs exposure ratio
> - Preferred jurisdictions (FCA vs Supreme vs state courts)
> - Fee structure preferences (hourly, fixed, conditional — note Australia's
>   prohibition on contingency fees)
> - Conflicts database / known adverse parties
> - Any "never sue" categories (e.g., certain industries, small quantum)
>
> I'll record them and apply them consistently from then on.

## Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> assessment below identifies potential issues, risks, and strategic
> considerations under Australian law. It does not constitute a legal
> opinion on merits or prospects. All litigation decisions, including the
> decision to commence proceedings, must be made by a qualified Australian
> solicitor after reviewing all relevant evidence and obtaining counsel's
> advice where appropriate. Limitation periods are jurisdictional and
> fact-specific — miscalculation can be fatal to a claim. I cannot be
> held liable for any loss or damage arising from reliance on this
> assessment.

## The Intake Framework

Work through the following seven-step framework. Every step must be addressed.
Where information is missing, flag it as a data gap rather than guessing.

### 1. Court Hierarchy — Which Court?

The first structural decision: which court or tribunal has jurisdiction, and
which is the best forum for this claim?

**Work through these questions in order:**

**A. Federal vs State jurisdiction**

Is there a federal head of power? The Federal Court's jurisdiction is limited
to matters arising under Commonwealth legislation. If the claim is purely
common law or state legislation, it generally belongs in the state courts.

| Claim Type | Federal Court? | Best State Forum |
|---|---|---|
| Corporations Act claims (insolvent trading, directors' duties, oppression) | Yes — FCA or FCFCOA | Supreme (commercial list) for larger |
| Australian Consumer Law (ACL) — misleading/deceptive conduct, consumer guarantees | Yes — FCA has ACL jurisdiction | Supreme or District/County |
| Trade practices / competition (CCA Part IV) | FCA exclusive | N/A |
| Intellectual property (Patents, Trade Marks, Designs, Copyright) | Yes — FCA | Supreme has concurrent jurisdiction |
| Contract (common law) | No (unless diversity + cross-vesting) | Supreme / District / Magistrates |
| Tort / negligence (common law) | No | Supreme / District / Magistrates |
| Employment (Fair Work Act) | FCA or FCFCOA (Division 2 for small claims up to $100K) | N/A for Fair Work claims |
| Administrative law (judicial review of Commonwealth decisions) | FCA (or FCFCOA for migration) | N/A |
| Defamation | No — state matter | Supreme or District (no lower court jurisdiction in most states) |

**B. Which state court level?**

| Court Level | Monetary Jurisdiction | Best For | Considerations |
|---|---|---|---|
| Supreme Court | Unlimited | Complex commercial disputes, defamation, large quantum, equitable relief, class actions | Highest costs. Specialist commercial lists in VIC, NSW. Costs follow event |
| District/County Court | Unlimited in VIC; up to $750K–$1.25M in other states | Mid-range disputes, personal injury, contract | Lower costs than Supreme. Jury possible in some states |
| Magistrates/Local Court | Up to $100K | Debt recovery, small contractual disputes, minor torts | Costs limited by scale. No pleadings in small claims division |
| VCAT / NCAT / QCAT | Varies by list (up to ~$100K for civil disputes) | Consumer disputes, tenancy, building, strata, retail leases | Generally no adverse costs. Inquisitorial. No strict pleadings |

**C. Specialist lists and divisions**

- **FCA Commercial and Corporations National Practice Area (NPA):** for
  corporations, contracts, banking, insurance. Specialist judges. Docket
  system — one judge manages the case from start to finish.
- **Supreme Court Commercial Court (VIC, NSW, QLD):** for larger commercial
  disputes. Specialist commercial judges. Shorter trial estimates.
- **FCFCOA Division 2 — Fair Work small claims:** claims up to $20K. No
  legal representation unless court permits. Costs not awarded except in
  exceptional circumstances.

**D. Cross-vesting**

Where a matter could be heard in either a federal or state court, the
cross-vesting scheme (Jurisdiction of Courts (Cross-vesting) Act 1987)
allows transfer. The test: which court is the more appropriate forum?
Factors: convenience, cost, specialist expertise, connection to the
jurisdiction.

**Output — Court recommendation:**

```
Recommended forum: [Court/Tribunal], [relevant list/division]
Alternative forum: [if applicable]
Reasoning: [federal vs state, quantum, complexity, specialist list benefit]
Key risk: [e.g., "District Court jurisdictional limit may constrain claim value"]
```

### 2. Limitation Period Check

This is the most time-critical element of intake. A cause of action that is
out of time is dead — no matter how strong the merits.

**For each potential cause of action, determine:**

- Date the cause of action accrued
- Applicable limitation period (state or Commonwealth, depending on the claim)
- Expiry date
- Any extension or suspension grounds
- Urgency rating

**Limitation periods by cause of action (state-specific):**

| Cause of Action | NSW | VIC | QLD | Cth |
|---|---|---|---|---|
| Contract | 6 years | 6 years | 6 years | 6 years |
| Tort (general) | 6 years | 6 years | 6 years | N/A (state) |
| Personal injury | 3 years (12yr longstop) | 3 years (12yr longstop) | 3 years | N/A |
| Defamation | 1 year | 1 year | 1 year | N/A |
| Building defects | 6 years (10 years major) | 6 years (10 years) | 6 years 6 months | N/A |
| ACL claims | 6 years | 6 years | 6 years | 6 years |
| Equity (by analogy to statute) | By analogy | By analogy | By analogy | By analogy |
| Property (land) | 12 years | 15 years | 12 years | N/A |

**Extension and suspension grounds:**

- **Disability:** where the plaintiff was under a disability (minority,
  mental incapacity) at the time the cause of action accrued. The limitation
  period may be suspended for the duration of the disability.
- **Fraud or concealment:** where the cause of action was concealed by fraud
  or mistake, time runs from discovery.
- **Personal injury — court discretion:** in most states, the court has a
  residual discretion to extend the limitation period for personal injury
  claims if it is "just and reasonable" to do so (e.g., Limitation Act 1969
  (NSW) s60G). *Brisbane South Regional Health Authority v Taylor* [1996]
  HCA 25 — prejudice to the defendant from delay is a powerful factor
  against extension.
- **Confirmations and acknowledgments:** a written acknowledgment of the debt
  or part-payment can reset the limitation clock for contract claims.

**Urgency rating:**

- 🔴 **CRITICAL: less than 3 months to expiry** — commence immediately or
  seek urgent instructions on extension
- 🟠 **WARNING: 3–6 months to expiry** — commence intake urgently, prepare
  proceedings
- 🟡 **MONITOR: 6–12 months to expiry** — no immediate crisis but don't delay
- 🟢 **COMFORTABLE: more than 12 months** — time to investigate and negotiate

**Output — Limitation assessment:**

```
Cause of action 1: [type]
  Accrual date: [date]
  Applicable period: [N] years (per [legislation])
  Expiry date: [date]
  Extension grounds: [none identified / disability / fraud / acknowledgment]
  Urgency: [🔴 / 🟠 / 🟡 / 🟢] — [rationale]

Overall urgency: [highest rating across all causes of action]
```

### 3. Costs Exposure Estimate

Australian litigation's defining feature: the loser pays. A client with a
strong claim can still lose money if they win less than the costs incurred.
Conversely, a respondent facing a weak claim can be confident of partial
recovery — but the party-party costs recovery rate (~60–70% of actual costs)
means even a successful party is out of pocket for the balance.

**A. Costs jurisdiction classification:**

| Classification | Where It Applies | Costs Rule |
|---|---|---|
| Standard costs | HCA, FCA, Supreme, District/County | Costs follow the event. Loser pays winner's party-party costs (~60–70% of actual) |
| Scale costs | Magistrates/Local Court, small claims | Costs limited by court scale. Typically not awarded for claims <$10K |
| No-costs | VCAT, NCAT, QCAT, Fair Work Commission (generally) | Each party bears own costs. Exception: unreasonable conduct |

**B. Estimate party-party costs:**

For each stage of the proceeding, estimate the likely recoverable costs if
successful, and the adverse costs exposure if unsuccessful.

| Stage | Estimated Actual Costs (Range) | Party-Party Recovery (~65%) | Adverse Costs if Lose |
|---|---|---|---|
| Pleadings and interlocutory steps | $15K–$50K | $10K–$32K | $10K–$32K |
| Discovery | $20K–$100K+ | $13K–$65K+ | $13K–$65K+ |
| Interlocutory applications (each) | $5K–$25K | $3K–$16K | $3K–$16K |
| Mediation | $10K–$30K | $6K–$20K | $6K–$20K |
| Trial preparation | $30K–$150K+ | $20K–$98K+ | $20K–$98K+ |
| Trial (per day) | $10K–$25K | $6K–$16K | $6K–$16K |
| Appeal | $30K–$100K+ | $20K–$65K+ | $20K–$65K+ |
| **Total (estimated range)** | **[Sum — low/high]** | **[~65% of sum]** | **[Same — adverse exposure]** |

**C. Calderbank strategy from day one:**

A Calderbank offer is a formal settlement offer made on a "without prejudice
save as to costs" basis. If the offer is not accepted and the offeror equals
or betters it at judgment, the offeror can seek indemnity costs from the date
of the offer (not just party-party costs — actual costs, subject to
reasonableness).

**At intake, consider:**

- Should a Calderbank offer be made immediately (before proceedings are
  commenced)? This is unusual but can be powerful — if the other side
  unreasonably refuses a reasonable pre-litigation offer, the costs leverage
  is significant.
- What is a realistic settlement range? This informs the offer quantum.
- What is the reasonable time the other side should have to consider it?
  (Typically 14–28 days, depending on complexity.)
- *Hazeldene's Chicken Farm v VWA* [2005] VSCA 298 factors: stage of
  proceedings, time allowed, extent of compromise, offeree's prospects,
  clarity of terms.

**D. Security for costs risk:**

If the plaintiff is a company with limited assets, or is overseas, the
defendant may seek security for costs. This requires the plaintiff to pay
money into court as security for the defendant's costs. If the plaintiff
cannot pay, the proceeding is stayed.

**At intake, assess:**

- Is the plaintiff an asset-poor entity? (Company with no assets other than
  the claim; individual with limited means; overseas plaintiff.)
- Is there a risk the defendant will seek security for costs?
- If security is ordered, can the client pay it?

**Output — Costs assessment:**

```
Costs jurisdiction: [Standard costs / Scale costs / No-costs]
Estimated party-party costs (plaintiff, if successful): [$ range]
Estimated adverse costs exposure (if unsuccessful): [$ range]
Adverse costs as % of amount in dispute: [%]
Calderbank strategy: [Should offer be made pre-litigation? At what quantum?]
Security for costs risk: [Low / Medium / High — rationale]
```

### 4. Parties and Jurisdiction Check

**A. Correct legal names and identifiers:**

- **Individual:** full legal name (as on passport or driver's licence),
  residential address for service. Check any trading names or aliases.
- **Company (Australian):** full legal name as registered with ASIC, ACN
  (Australian Company Number), ABN (Australian Business Number). Search ASIC
  register at https://connectonline.asic.gov.au/ to confirm registration
  status, current directors, and registered office.
- **Company (foreign):** ARBN (Australian Registered Body Number) if
  registered in Australia. If not registered, full legal name and registered
  address in place of incorporation. Service may require leave under court
  rules or the Hague Service Convention.
- **Trust:** name of the trust, name and ACN/ABN of the trustee. Note: the
  trustee is the proper party, not the trust itself.
- **Partnership:** all partners (unless the partnership is registered under
  a business name — check state partnership legislation for capacity to sue
  in the firm name).
- **Government:** correct legal name of the department or agency. Note that
  the Crown in right of the Commonwealth or a State may be the proper
  defendant — check the Crown Proceedings Act in the relevant state.

**B. Capacity to sue and be sued:**

- **Minors:** may sue by a litigation guardian (next friend). Limitation
  period may be suspended during minority.
- **Persons under disability:** litigation guardian required. Check whether
  the limitation period is suspended.
- **Deceased persons:** estate must be represented. Executor or administrator
  sues in their capacity as legal personal representative.
- **Bankrupts:** a bankrupt's right to sue for personal injury vests in the
  trustee in bankruptcy. For other claims, check whether the cause of action
  accrued before or after bankruptcy.
- **Companies in liquidation:** the liquidator has conduct of proceedings
  (with court or creditor approval for certain steps).

**C. Joinder considerations:**

- Are there necessary parties who must be joined? (e.g., all parties to a
  contract that is sought to be set aside; all co-owners of property.)
- Are there proper parties who should be joined for efficiency? (e.g.,
  multiple defendants whose liability arises from the same transaction.)
- Is there a risk of a *Anshun* estoppel if a party that could have been
  joined is not? (*Port of Melbourne Authority v Anshun Pty Ltd* [1981] HCA
  45 — a party may be estopped from raising a claim in later proceedings if
  it was so closely connected to the subject matter of the first proceedings
  that it was unreasonable not to raise it.)

**D. Jurisdiction — which state, and why:**

If the dispute has cross-border elements (parties in different states,
events spanning multiple states), determine:

- **Where did the cause of action arise?** The tort is committed where the
  damage occurs, not where the act was done. A contract is made where the
  acceptance is communicated.
- **Where are the parties located?** Convenience favours the defendant's
  home jurisdiction.
- **Which state's law applies?** The *lex fori* (law of the forum) governs
  procedure. The *lex causae* (law of the cause) governs substance. Choice
  of law rules may point to a different state's law.
- **Cross-vesting transfer:** if proceedings are commenced in one state but
  should be heard in another, the court may transfer under the cross-vesting
  legislation. This adds cost and delay — best to get it right at intake.

**Output — Parties and jurisdiction:**

```
Plaintiff(s):
  1. [Full legal name], [ACN/ABN], [capacity]
  2. [Full legal name], [capacity]
  [Litigation guardian required? Yes / No]

Defendant(s):
  1. [Full legal name], [ACN/ABN], [capacity to be sued?]
  2. [Full legal name], [capacity]

Joinder issues: [None / Necessary parties missing / Anshun risk]

Jurisdiction: [State/Commonwealth] — [rationale]
Service issues: [None / Hague Convention / leave required]
```

### 5. Preliminary Merits Assessment

This is not a full legal opinion. It is a structured preliminary assessment
to determine whether there is a viable cause of action worth investigating
further.

**A. Cause of action identification:**

For each potential cause of action, identify:

| Element | Analysis |
|---|---|
| Cause of action | [e.g., Breach of contract; Negligence; Breach of fiduciary duty; Misleading or deceptive conduct (s18 ACL); Defamation] |
| Key facts supporting | [Specific facts that go to each element] |
| Key facts against | [Facts that undermine any element] |
| Available evidence | [Documents, witnesses, admissions] |
| Missing evidence | [What needs to be obtained] |
| Defences likely | [Limitation, contributory negligence, proportionate liability, statutory defences, set-off] |

**B. Available remedies:**

| Remedy | Available? | Assessment |
|---|---|---|
| Damages (compensatory) | Yes / No | [Basis for quantification, range] |
| Equitable compensation | Yes / No | [Alternative to common law damages] |
| Account of profits | Yes / No | [Breach of fiduciary duty or IP] |
| Specific performance | Yes / No | [Contracts for land or unique goods] |
| Injunction (final) | Yes / No | [Ongoing breach, irreparable harm] |
| Injunction (interlocutory) | Yes / No | [Urgency, balance of convenience] |
| Declaratory relief | Yes / No | [Uncertainty about legal rights] |
| Interest (pre-judgment) | Yes / No | [Court has discretion — s51A FCA Act, s58 Supreme Court Act (Vic)] |
| Costs | Yes / No | [Party-party costs if successful] |

**C. Prospects classification:**

- **STRONG (60%+):** The cause of action is well-established in law, the
  facts are supported by documentary evidence, the quantum is significant,
  and there are no obvious defences. Counsel should be briefed.
- **REASONABLE (40%–60%):** There is a viable argument, but there are
  contested facts, a novel legal question, or a credible defence. Further
  investigation and counsel's advice are essential before commencing.
- **WEAK (<40%):** The claim faces significant legal or factual hurdles.
  The risk of an adverse costs order outweighs the potential recovery. The
  client should be advised against commencing unless there are non-legal
  reasons to proceed (reputation, principle, commercial necessity).

**Output — Merits assessment:**

```
Overall prospects: [STRONG / REASONABLE / WEAK]

Cause of action 1: [type] — prospects [STRONG / REASONABLE / WEAK]
  Key strengths: [list]
  Key risks: [list]

Cause of action 2: [type] — prospects [STRONG / REASONABLE / WEAK]
  ...

Quantum (best estimate): $[low]–$[high] (midpoint: $[mid])
Primary remedy sought: [damages / injunction / specific performance / etc.]
```

### 6. Urgency and Evidence Preservation

**A. Limitation urgency:**

Already addressed in section 2. Restate the highest urgency rating and the
consequence of missing the deadline.

**B. Injunctive urgency:**

Is there an immediate need for an interlocutory injunction?

- Freezing order (Mareva order): is there a real risk the defendant will
  dissipate assets before judgment? If yes, this is urgent — apply ex parte.
- Search order (Anton Piller): is there credible evidence the defendant will
  destroy documents or evidence? If yes, this is urgent.
- Interlocutory injunction to preserve the status quo: is the defendant
  about to do something irreversible? (e.g., demolish a building, transfer
  an asset, terminate a contract.) If yes, consider urgent application.

**C. Evidence preservation and legal hold:**

Australian courts take a dim view of spoliation. The destruction of relevant
documents after litigation is anticipated can result in adverse inferences,
costs orders, and (in egregious cases) contempt.

**At intake, consider:**

- Should a legal hold notice be issued immediately? A legal hold suspends
  the ordinary document destruction policies of an organisation and requires
  the preservation of all documents potentially relevant to the matter.
- What categories of documents are likely to be relevant?
- Who needs to receive the legal hold notice? (Relevant employees, IT,
  document management, external advisors.)
- Are there third parties who hold relevant documents? (Accountants, banks,
  counterparties.) Consider whether a notice to preserve should be sent.
- Are there documents at risk of routine destruction? (Email retention
  policies, auto-delete settings, backup rotation cycles.)

**Output — Urgency and preservation:**

```
Limitation urgency: [🔴 / 🟠 / 🟡 / 🟢] — [action required by date]
Injunctive urgency: [None / Immediate — describe]
Legal hold required: [Yes / No]
  Categories to preserve: [list]
  Recipients: [who needs the notice]
  Third-party document preservation: [list if applicable]
```

### 7. Conflicts Check and Retainer

**A. Conflicts check:**

Before accepting instructions, check for conflicts:

- Has the firm acted for any of the proposed defendants? (Current client
  conflict.)
- Has the firm previously acted for any of the proposed defendants in a
  related matter? (Former client conflict — confidential information risk.)
- Is there any personal relationship between any solicitor in the firm and
  any party, witness, or the subject matter of the dispute?
- Is there a risk of a conflict between co-plaintiffs? (If representing
  multiple plaintiffs, ensure their interests are aligned and obtain
  informed consent to joint representation.)

**B. Retainer and costs agreement:**

Under the Legal Profession Uniform Law (LPUL), which applies in NSW and VIC
(and with variations in other states), a costs agreement must:

- Be in writing (or evidenced in writing)
- Set out the basis on which costs will be calculated (hourly rates, fixed
  fee, scale, or conditional)
- Disclose the client's right to:
  - Negotiate the costs agreement
  - Receive a bill of costs
  - Have costs assessed (taxed) by an independent costs assessor
  - An estimate of total costs (or a range, with an explanation of variables)
  - Information about the solicitor's obligations under the LPUL
- For conditional costs agreements (where the solicitor's fees are contingent
  on a successful outcome): additional requirements apply, including a cooling-
  off period and a clear statement of the uplift fee (capped at 25% of the
  costs otherwise payable — note: Australian solicitors cannot charge a
  percentage of the verdict; only an uplift on their fees).

**Note on litigation funding:** If the matter is to be funded by a
third-party litigation funder, the funder must hold an Australian Financial
Services Licence (AFSL). The funding agreement must be disclosed to the
client and (in class actions) to the court.

**At intake, flag:**

- Is there a costs agreement in place? If not, one must be signed before
  any substantive work is done.
- Is the client aware of the adverse costs risk? The costs agreement should
  address this — the client needs to understand that if they lose, they will
  likely pay the other side's costs.
- Has the client been advised about after-the-event (ATE) insurance? ATE
  insurance can cover adverse costs exposure but is not widely available
  in Australia compared to the UK.
- Does the client have the financial capacity to fund the litigation through
  to trial? If not, is litigation funding available?

**Output — Conflicts and retainer:**

```
Conflicts check: [Clear / ISSUE — describe]
Retainer status: [Costs agreement in place / Required before work commences]
Costs disclosure: [Given / Pending — must be provided]
Adverse costs risk disclosed: [Yes / Pending]
Client financial capacity: [Sufficient / Concern — describe]
```

## Go/No-Go Recommendation

Synthesise all the above into a clear recommendation:

- **GO:** Merits are strong, limitation period is comfortable, adverse costs
  exposure is proportionate to the amount in dispute, no conflict or capacity
  issues. Proceed to matter-briefing-au and instruction of counsel.
- **CONDITIONAL GO:** Proceed only if certain conditions are met — e.g.,
  counsel's positive advice, resolution of a specific evidence gap, or a
  costs agreement on terms the client accepts.
- **NO-GO:** Merits are weak, limitation period has expired (and no viable
  extension argument), adverse costs exposure exceeds the amount in dispute,
  or the client cannot fund the litigation.

## Output Format

```markdown
## Matter Assessment: [Client] v [Proposed Defendant(s)]

[Disclaimer — always include]

### 1. Court Recommendation
- Recommended forum: [Court/Tribunal], [relevant list]
- Alternative: [if applicable]
- Reasoning: [summary]

### 2. Limitation Periods
| Cause of Action | Accrual Date | Expiry Date | Urgency |
|---|---|---|---|
| [Type] | [Date] | [Date] | [🔴/🟠/🟡/🟢] |

### 3. Costs Exposure
| Item | Amount |
|---|---|
| Amount in dispute | $[range] |
| Estimated party-party costs (if successful) | $[range] |
| Estimated adverse costs exposure (if unsuccessful) | $[range] |
| Adverse costs as % of claim | [%] |
| Costs jurisdiction | [Standard / Scale / No-costs] |
| Security for costs risk | [Low / Medium / High] |

### 4. Parties
- Plaintiff(s): [detailed — name, ACN/ABN, capacity]
- Defendant(s): [detailed — name, ACN/ABN, capacity]
- Jurisdiction: [State/CTH] — [rationale]

### 5. Merits
- Overall prospects: [STRONG / REASONABLE / WEAK]
- Cause of action 1: [type] — [prospects]
- Quantum: $[low]–$[high]

### 6. Urgency
- Limitation: [🔴/🟠/🟡/🟢] — [action by date]
- Injunction needed: [Yes / No]
- Legal hold: [Required / Not required]

### 7. Conflicts and Retainer
- Conflicts: [Clear / Issue — describe]
- Costs agreement: [In place / Required]
- Funding capacity: [Sufficient / Concern]

### Recommendation

**[GO / CONDITIONAL GO / NO-GO]**

[Rationale — 2–4 sentences tying together the key factors]

Conditions (if CONDITIONAL GO):
1. [Condition]
2. [Condition]

---
Prepared by: [AI; not legal advice; must be reviewed by a solicitor]
```

## What This Skill Does Not Do

- It does not provide a definitive statement of prospects. That requires
  counsel's opinion after reviewing all evidence.
- It does not calculate limitation periods authoritatively. The dates are
  estimates based on the information provided — a solicitor must verify
  the accrual date and any extension grounds.
- It does not guarantee recovery of costs. Costs are always discretionary
  — the court may depart from the "costs follow the event" rule in
  appropriate cases.
- It does not replace a formal conflicts check by the firm's conflicts
  system or a practising solicitor.
- It does not constitute a costs disclosure or a binding costs agreement.
  Those must be prepared and signed in compliance with the LPUL.

## References

**Key cases:**

- *Brisbane South Regional Health Authority v Taylor* [1996] HCA 25 —
  limitation periods, prejudice from delay
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1996/25.html
- *Hazeldene's Chicken Farm v VWA* [2005] VSCA 298 — Calderbank offer
  principles
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/vic/VSCA/2005/298.html
- *Aon Risk Services v ANU* [2009] HCA 27 — case management, late amendments
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/27.html
- *Port of Melbourne Authority v Anshun Pty Ltd* [1981] HCA 45 — Anshun
  estoppel, joinder implications
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1981/45.html
- *Batistatos v RTA (NSW)* [2006] HCA 27 — limitation period extensions
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2006/27.html

**Legislation:**

- Limitation Act 1969 (NSW): https://www.austlii.edu.au/au/legis/nsw/consol_act/la1969133/
- Limitation of Actions Act 1958 (Vic): https://www.austlii.edu.au/au/legis/vic/consol_act/loaa1958258/
- Limitation of Actions Act 1974 (Qld): https://www.austlii.edu.au/au/legis/qld/consol_act/loaa1974258/
- Federal Court of Australia Act 1976: https://www.austlii.edu.au/au/legis/cth/consol_act/fcoaa1976249/
- Legal Profession Uniform Law (NSW): https://www.austlii.edu.au/au/legis/nsw/consol_act/lpul2014337/
- Legal Profession Uniform Law Application Act 2014 (Vic): https://www.austlii.edu.au/au/legis/vic/consol_act/lpulaa2014529/

**Online tools:**

- ASIC Register Search: https://connectonline.asic.gov.au/
- ABN Lookup: https://abr.business.gov.au/
- Federal Court National Court Framework: https://www.fedcourt.gov.au/law-and-practice/national-court-framework

**Related skills:**

- `matter-briefing-au` — brief to counsel or solicitor, statement of claim
  essentials
- `litigation-risk-scan-au` — agent-side pre-filing risk assessment scan
- `demand-au` — letters of demand and statutory demands
- `privilege-scan-au` — identify privileged documents for discovery
