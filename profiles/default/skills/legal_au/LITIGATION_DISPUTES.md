# Australian Civil Litigation & Disputes

## Court Hierarchy

### Federal Courts

| Court | Jurisdiction | Key Features |
|---|---|---|
| **High Court of Australia (HCA)** | Constitutional matters, appeals by special leave | 7 Justices. Final appellate court. Sits in Canberra, also circuits |
| **Federal Court of Australia (FCA)** | Federal law: corporations, trade practices, tax, IP, ADM, native title, bankruptcy, industrial (Fair Work) | Single judge at first instance. Full Court (3 judges) for appeals. National court — sits in all capital cities |
| **Federal Circuit and Family Court of Australia (FCFCOA)** | Family law (Division 1), general federal law (Division 2): migration, bankruptcy, Fair Work small claims, ADM, human rights | Lower-value federal matters. Division 2: claims up to $100K (Fair Work small claims: $20K). Less formal than FCA |
| **Administrative Appeals Tribunal (AAT)** | Merits review of government decisions: Centrelink, migration, NDIS, veterans, FOI, taxation | Not a court — inquisitorial. Replaced by Administrative Review Tribunal (ART) from Oct 2024 |

### State Courts (VIC example — similar in other states)

| Court | Civil Jurisdiction | Key Features |
|---|---|---|
| **Supreme Court** | Unlimited civil. Commercial Court, Common Law, Equity divisions | Trial Division (single judge) and Court of Appeal (3 judges). Appeals from VCAT on questions of law. Associate Judge for interlocutory matters |
| **County Court (VIC) / District Court (NSW, QLD, WA)** | Unlimited civil (VIC), up to $750K (some states) | Intermediate court. Jury trials possible (rare in civil). Damages claims, personal injury, contract disputes |
| **Magistrates' Court (VIC) / Local Court (NSW)** | Up to $100K (VIC), up to $100K (NSW General Division) | Summary jurisdiction. Less formal. Costs limited. No pleadings in small claims |
| **VCAT / NCAT / QCAT** | Civil and administrative. Consumer, tenancy, strata, guardianship, building, planning | Inquisitorial. Low cost. No adverse costs generally. Lawyers not required. Orders up to jurisdiction limit |

### Court Hierarchy Diagram

```
                    High Court of Australia
                           |
              +------------+------------+
              |                         |
    Federal Court of Australia    State/Territory
    (Full Court — appeals)        Supreme Courts
              |                   (Court of Appeal)
    Federal Court of Australia           |
    (Single Judge)              State Supreme Court
              |                   (Trial Division)
    FCFCOA (Division 2)                  |
                              State District/County Courts
                                         |
                              State Magistrates/Local Courts
                                         |
                              VCAT / NCAT / QCAT / etc.
```

### Cost Jurisdictions — The Loser Pays Rule

This is the single most important feature of AU litigation. Costs orders can exceed
the amount in dispute.

| Jurisdiction | Costs Rule |
|---|---|
| HCA, FCA, Supreme, District/County | **Costs follow the event.** Loser pays winner's costs (generally ~60-70% of actual costs). Court has discretion (s43 FCA Act, s24 Supreme Court Act (Vic)) |
| Magistrates/Local Court | Costs limited by scale. Generally not awarded in small claims (<$10K) |
| VCAT / NCAT / QCAT | **Generally no costs.** Each party bears own. Exception: s109 VCAT Act — costs if party conducted proceeding vexatiously, unreasonably, or to cause disadvantage |
| Fair Work Commission | No costs generally. Exception: s611 — unreasonable act or omission |

**Calderbank offers** (formal without-prejudice settlement offers):
- If you make a Calderbank offer that is rejected, and you equal or beat it at judgment,
  you can seek indemnity costs from the date of the offer
- Must be a genuine offer of compromise, open for reasonable time, clear in terms
- Key case: *Hazeldene's Chicken Farm v VWA* [2005] VSCA 298

**Offers of compromise** (under court rules):
- Formal offers under UCPR. Different consequences to Calderbank
- If plaintiff rejects defendant's offer and doesn't beat it → plaintiff pays
  defendant's costs from the offer date (indemnity basis in some jurisdictions)

### Limitation Periods

**General rule:** limitation periods run from the date the cause of action accrues.
Tort: date of damage (not date of act). Personal injury: date of discoverability
in some states.

| Cause of Action | NSW | VIC | QLD | CTH |
|---|---|---|---|---|
| Contract | 6 years | 6 years | 6 years | 6 years (s45 Limitation Act) |
| Tort (general) | 6 years | 6 years | 6 years | N/A (state) |
| Personal injury | 3 years (12yr longstop) | 3 years (12yr longstop) | 3 years | N/A (state) |
| Defamation | 1 year | 1 year | 1 year | N/A (state) |
| Property (land) | 12 years | 15 years | 12 years | N/A (state) |
| Equity (by analogy) | By analogy to statute | By analogy | By analogy | By analogy |
| Building defects (major) | 6 years | 6 years (10 years) | 6 years 6 months | N/A (state) |
| Consumer (ACL) | 6 years (s236(2)) | 6 years | 6 years | 6 years |
| Unfair contract terms | 6 years | 6 years | 6 years | 6 years |

**Extending limitation periods:**
- Disability (minority, mental incapacity) — clock stops during disability
- Fraud/concealment — runs from discovery
- Personal injury — court discretion to extend in some states (just and reasonable)
- *Brisbane South Regional Health Authority v Taylor* [1996] HCA 25 — prejudice to
  defendant from delay is a significant factor against extension

### Legal Professional Privilege

| Type | Test | Source |
|---|---|---|
| **Legal advice privilege** | Confidential communication between client and lawyer for the **dominant purpose** of giving or receiving legal advice | s118 Evidence Act (Cth) |
| **Litigation privilege** | Confidential communication or document between client/lawyer and third party for the **dominant purpose** of existing or anticipated litigation | s119 Evidence Act (Cth) |
| **Common interest privilege** | Shared privilege where multiple parties have a common interest in the subject matter | Common law |
| **Joint privilege** | Where two or more persons jointly retain a lawyer | Common law |

**Key cases:**
- *Esso Australia Resources v Commissioner of Taxation* [1999] HCA 67 — "dominant purpose"
  test (not "sole purpose"). The ruling, not a dissenting judgment, is the test
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1999/67.html
- *Expense Reduction Analysts v Armstrong* [2013] HCA 46 — waiver of privilege by inadvertent
  disclosure. Test: would a reasonable person in the position of the party entitled to the
  privilege consider the disclosure to be inconsistent with maintaining confidentiality?
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2013/46.html
- *AWB Ltd v Cole* [2006] FCA 571 — privilege in context of regulatory investigations
- *Commissioner of Taxation v PricewaterhouseCoopers* [2022] FCA 152 — legal advice by
  in-house counsel can attract privilege. Dominant purpose test applies same as external

**Waiver:** Privilege can be waived expressly or by conduct (putting privileged
communications in issue, partial disclosure that is misleading without the full
context). Once waived, it's waived for the whole subject matter — not just the
disclosed part.

### Discovery / Disclosure

| Feature | Federal Court (FCA) | State Supreme (VIC) | Notes |
|---|---|---|---|
| Standard | Standard discovery (categories of documents) | General discovery or by categories | Parties must specify categories |
| Scope | Documents in party's control relevant to a fact in issue | Same | "Control" = possession, custody, or right to possession |
| Electronic | Practice Note GPN-TECH — technology-assisted review, predictive coding | Similar in VIC | Parties expected to use TAR for large volumes |
| Objections | Privilege (LPP, without prejudice, public interest immunity) | Same | Privilege list must be served |
| Continuing obligation | Yes — ongoing duty to discover documents that come into existence or to party's attention | Same | Must update discovery affidavit if new documents found |
| Pre-action discovery | Available to determine identity of potential defendant or whether cause of action exists | Same | Must show reasonable inquiries made, document relevant to potential claim |

### Without Prejudice Privilege

Communications in genuine settlement negotiations are privileged and cannot
be adduced in evidence on the substantive issues. Applies to:
- Letters marked "without prejudice"
- Settlement discussions and meetings
- Mediations (additional statutory privilege under mediation legislation)

Exceptions:
- To prove a settlement was reached and its terms
- To establish estoppel or variation by subsequent conduct
- To rebut allegations of undue influence or fraud
- Calderbank offers (privilege is waived when the offer is relied on for costs)

### Pleadings

Australian litigation is pleadings-based:
- **Statement of claim** — plaintiff's case: material facts (not evidence), causes
  of action, relief sought
- **Defence** — respond to each allegation: admit, deny, or not admit. Raise
  affirmative defences (limitation, contributory negligence, etc.)
- **Reply** — plaintiff's response to new matters in defence
- **Particulars** — required to define issues, prevent surprise, enable fair trial
- **Strike-out** — pleadings can be struck out if they disclose no reasonable
  cause of action, are scandalous/frivolous/vexatious, or may prejudice fair trial

**Amendment:** Leave required after close of pleadings. Case management principles
from *Aon Risk Services v ANU* [2009] HCA 27 — late amendments causing delay
and wasted costs will be scrutinised heavily. No longer a "liberal" approach.

### Key Interlocutory Steps

| Step | Purpose | Test |
|---|---|---|
| **Injunction (interlocutory)** | Preserve status quo pending trial | Serious question to be tried + balance of convenience (or probability of success + balance of convenience) |
| **Freezing order (Mareva)** | Prevent dissipation of assets | Risk of dissipation + strong arguable case + balance of convenience |
| **Search order (Anton Piller)** | Preserve evidence at risk of destruction | Strong prima facie case + real possibility evidence will be destroyed |
| **Security for costs** | Protect defendant from unenforceable costs order | Reason to believe plaintiff cannot pay adverse costs + discretionary factors |
| **Summary judgment** | No real prospect of success (plaintiff or defendant) | Clearly no defence OR case hopeless. High bar. No trial of contested facts |
| **Strike out** | Pleadings deficient | No reasonable cause of action, embarrassing, abuse of process |
| **Subpoena** | Compel production of documents or attendance | Legitimate forensic purpose + not oppressive + no privilege |
| **Notice to produce** | Require party to produce documents at hearing | Documents relevant to a fact in issue |

### Settlement

**Calderbank offers:**
- Formal letter marked "without prejudice save as to costs"
- Must state: offer amount/terms, open for specified period, clear it's a
  Calderbank offer
- If not accepted and not beaten at judgment → court considers whether
  rejection was unreasonable. If yes → indemnity costs
- Hazeldene's factors: stage of proceedings, time allowed, extent of compromise,
  offeree's prospects, clarity of terms

**Offers of compromise (Formal):**
- Made under court rules (Form 60 in VIC, UCPR in NSW)
- More formal than Calderbank — specific form and service rules
- Different costs consequences (automatic in some jurisdictions)

**Deeds of settlement:**
- Full and final settlement of all claims
- Release (mutual or one-way)
- Confidentiality clause (standard)
- No admissions clause
- GST treatment of settlement sum

### Appeals

| Court | Time Limit | Leave Required? | Standard of Review |
|---|---|---|---|
| HCA (from Full Court FCA or State CA) | 28 days (special leave) | Yes — special leave required | Error of law. Public importance or interests of justice |
| FCA Full Court (from single judge) | 28 days | Generally as of right (interlocutory: leave) | Error of law or fact. Rehearing — can admit fresh evidence |
| State Court of Appeal (from Trial Division) | 28 days (VIC: 42 days for some) | Generally as of right (interlocutory: leave) | Rehearing. Error of law or fact |
| District/County to CA | 28 days | As of right | Rehearing |
| Magistrates to District/Supreme | 28 days | Varies by state and amount | Usually as of right |

### Representative Proceedings (Class Actions)

- **Part IVA Federal Court Act** — representative proceedings where 7+ persons
  have claims against the same person arising out of the same, similar, or
  related circumstances
- **Opt-out model** — group members are included unless they opt out
- **Common fund orders** (CFOs) — litigation funders' percentage approved by court
  from total settlement. Controversial since *BMW v Brewster* [2019] HCA 45 which
  cast doubt on CFOs at settlement. Subsequently partially restored by legislation
- **No certification** — Australian class actions don't need class certification
  (unlike US). Commencement alone creates the class
- **Competing class actions** — where multiple firms file against same defendant,
  court chooses one to proceed and stays others (the "multiplicity" problem)
- **Litigation funders** — heavily involved. Must hold AFSL. Increasing regulation
- **Settlement approval** — court must approve settlement as fair and reasonable

### Subpoenas and Third-Party Discovery

- **Subpoena for production** — require non-party to produce documents to court
  (not to the issuing party). Parties inspect at registry
- **Subpoena to give evidence** — require attendance at trial
- **Subpoena duces tecum** — both production and attendance
- **Setting aside subpoena** — grounds: no legitimate forensic purpose, oppressive,
  fishing expedition, privilege, abuse of process
- **Notice to produce** (to a party) — require production of documents mentioned
  in pleadings, affidavits, or witness statements. Simpler than subpoena
- **Preliminary discovery** — pre-action discovery to identify defendant or
  determine whether cause of action exists (must show reasonable inquiries made)

## Key Cases

1. **Aon Risk Services v ANU** [2009] HCA 27 — case management trumps liberal
   amendment. Late amendments causing delay and wasted costs will be refused
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/27.html

2. **Expense Reduction Analysts v Armstrong** [2013] HCA 46 — waiver of privilege
   by inadvertent disclosure. Reasonable person test
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2013/46.html

3. **Briginshaw v Briginshaw** [1938] HCA 34 — civil standard of proof
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1938/34.html

4. **Brisbane South Regional Health Authority v Taylor** [1996] HCA 25 —
   limitation periods: prejudice from delay is significant factor against extension
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1996/25.html

5. **Esso Australia Resources v Commissioner of Taxation** [1999] HCA 67 —
   dominant purpose test for LPP
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1999/67.html

6. **Hazeldene's Chicken Farm v VWA** [2005] VSCA 298 — Calderbank offer principles
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/vic/VSCA/2005/298.html

7. **Batistatos v RTA (NSW)** [2006] HCA 27 — limitation periods, extension
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2006/27.html

8. **Codelfa Construction v State Rail Authority of NSW** [1982] HCA 24 —
   contract construction, implied terms, frustration
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1982/24.html

9. **Waltons Stores v Maher** [1988] HCA 7 — promissory estoppel
   https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1988/7.html

10. **BMW Australia v Brewster** [2019] HCA 45 — common fund orders in class actions
    https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2019/45.html

## Legislation Links

- Federal Court of Australia Act 1976: https://www.austlii.edu.au/au/legis/cth/consol_act/fcoaa1976249/
- Federal Court Rules 2011: https://www.austlii.edu.au/au/legis/cth/consol_reg/fcr2011218/
- Evidence Act 1995 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ea199580/
- Civil Procedure Act 2010 (Vic): https://www.austlii.edu.au/au/legis/vic/consol_act/cpa2010167/
- UCPR 2005 (NSW): https://www.austlii.edu.au/au/legis/nsw/consol_reg/ucpr2005305/
- VCAT Act 1998: https://www.austlii.edu.au/au/legis/vic/consol_act/vcata1998360/
