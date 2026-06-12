---
name: matter-briefing-au
description: >
  Prepare briefs to counsel (barristers) and solicitors for Australian
  litigation. Covers brief structure (cover sheet, chronology, key
  documents, statement of issues, summary of facts, legal analysis, evidence
  assessment, orders sought, list of authorities), statement of claim
  essentials (material facts not evidence, causes of action, particulars,
  relief), defence drafting (admit/deny/not admit, affirmative defences,
  set-off, cross-claim), affidavit vs witness statement distinction (FCA vs
  state Supreme Court rules), AGLC4 citation format, AustLII links for all
  cited cases, instructions to barrister (advice, conference, or appearance
  brief), and without prejudice settlement briefs. Use when someone says
  "brief counsel", "prepare a brief", "instructions to barrister",
  "draft statement of claim", "draft defence".
argument-hint: "[describe the matter and the type of brief needed — brief to advise, brief to appear, or brief to settle]"
---

# Matter Briefing — Australian Litigation

## Purpose

This skill covers the preparation of briefs in Australian litigation — the
structured packages of instructions, documents, and analysis that solicitors
provide to barristers (and occasionally to other solicitors) to obtain advice,
settle pleadings, or appear at hearings. A well-prepared brief is the
difference between counsel understanding the case in an hour and spending
a day puzzling over a disorganised pile of papers. Australian practice has
specific conventions: briefs are typically delivered as a single indexed PDF
(or, increasingly, an electronic brief on a USB or secure portal), with a
cover sheet, chronology, and a structured memorandum of instructions.

This skill also covers the essential elements of pleadings — statements of
claim and defences — which are often included in the brief to counsel for
settlement. Australian litigation is pleadings-based: the statement of claim
defines the case the defendant must meet. Getting the pleadings right is
foundational.

## Load the Reference

Before preparing any brief or pleading, read:

1. `/Users/max/Code/vibelaw/au/reference/LITIGATION_DISPUTES.md` — court
   hierarchy, costs, limitation periods, pleadings, key cases
2. The applicable court rules:
   - Federal Court Rules 2011 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_reg/fcr2011218/
   - UCPR 2005 (NSW): https://www.austlii.edu.au/au/legis/nsw/consol_reg/ucpr2005305/
   - Supreme Court (General Civil Procedure) Rules 2015 (Vic): https://www.austlii.edu.au/au/legis/vic/consol_reg/scgcpr2015586/
3. The AGLC4 (Australian Guide to Legal Citation, 4th edition) for citation
   format: https://law.unimelb.edu.au/mulr/aglc
4. The practice profile at `~/.claude/plugins/config/legal_au/litigation/CLAUDE.md`
   → `## Playbook` → `Briefing preferences`

If the practice profile doesn't exist yet, say:

> I need your briefing conventions before I can prepare a brief. Run the
> litigation cold-start interview to set it up, or tell me:
> - Your preferred barristers' chambers and any standing relationships
> - Preferred brief format (single PDF with hyperlinked index / hard copy
>   with tabs / secure electronic portal)
> - AGLC4 compliance requirements (citations, pinpoint references)
> - Any internal document numbering or pagination system
> - Preferred pleading style (traditional / simplified / commercial list)
>
> I'll record them and apply them consistently from then on.

## Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> brief template, pleadings, and legal analysis below are drafting tools
> and should be reviewed and settled by a qualified Australian solicitor
> or barrister before filing or service. Pleadings have serious consequences
> — a poorly pleaded statement of claim can be struck out, and a poorly
> pleaded defence can result in admissions that are difficult to withdraw.
> I cannot be held liable for any loss or damage arising from reliance on
> this material.

## The Briefing Framework

### 1. Brief Structure

Every brief to counsel must include the following sections, in this order.
A brief is a numbered, indexed, paginated bundle.

**A. Cover sheet (front page)**

The cover sheet answers: who, what, when, and for what purpose.

```
BRIEF TO [COUNSEL / SOLICITOR]

[Name of barrister / solicitor]
[List A / Floor, Chambers / Firm]
[Address]

MATTER: [Client name] v [Other party name]
COURT: [Court] [Division/List if applicable]
PROCEEDING NO: [Court file number — or "Not yet filed"]

BRIEF TYPE: [To advise / To appear / To settle pleadings / Conference brief]

SOLICITOR: [Firm name]
[Firm address]
[Phone / Email]
REFERENCE: [Firm matter number]

DATE: [Date of delivery]
```

**B. Index**

List every document in the brief by tab number, description, date, and page
number. For electronic briefs, include hyperlinks.

**C. Chronology**

A neutral, factual timeline from the earliest relevant event to the present.
Each entry: date, event, source document (tab number). No argument. No
characterisation. Just the facts in order.

**D. List of key documents**

Identify the 10–20 most important documents by tab number and summarise
their significance in one sentence each. This allows counsel to read the
critical documents first.

**E. Statement of issues**

List the legal and factual issues, numbered, in the order they should be
addressed. For a brief to advise, frame each as a question:

1. Was there a binding contract formed on [date]?
2. If yes, did [party] breach the contract by [conduct]?
3. If yes, what is the measure of damages?
4. Is the claim barred by the limitation period under [legislation]?

**F. Summary of facts**

A narrative summary of the facts in chronological order. This is the
solicitor's synthesis — highlight the facts that are favourable and
unfavourable. Identify evidential gaps. This section should be thorough
but concise: counsel can read the documents for detail.

**G. Legal analysis**

For each issue identified:

1. State the applicable legal principles (statute, common law, equity)
2. Apply the principles to the facts
3. Identify weaknesses and counter-arguments
4. Note any unsettled or developing areas of law
5. Cite all authorities in AGLC4 format with AustLII links

**H. Evidence assessment**

For each key witness:

- Name, relationship to the parties, availability
- Summary of expected evidence (favourable and unfavourable)
- Any credibility issues (prior inconsistent statements, criminal record,
  interest in the outcome)
- Whether a proof of evidence has been taken

For key documents:

- Authenticity (can it be proved?)
- Admissibility (hearsay, opinion, business records exception)
- Weight (contemporaneous vs later reconstruction)

**I. Orders sought**

State precisely what orders the client seeks. For a brief to appear at an
interlocutory hearing, set out the specific orders sought and the grounds
for each. For a brief to settle a statement of claim, set out the relief
claimed.

**J. List of authorities**

All cases, statutes, and regulations referred to in the brief, in AGLC4
format, with AustLII or other open-access links. Divide into:

- Cases
- Legislation
- Secondary sources (texts, articles, law reform reports)

**K. Instructions**

State clearly what counsel is asked to do:

- **Brief to advise:** "Counsel is briefed to advise on [issues]. Counsel
  is requested to provide a written advice addressing the questions set out
  in the Statement of Issues, and to settle the enclosed draft statement of
  claim. A conference is requested [before/after] the advice."
- **Brief to appear:** "Counsel is briefed to appear for the plaintiff at
  the directions hearing listed on [date] at [time] before [judicial officer].
  Counsel is requested to seek the orders set out in section I above."
- **Brief to settle pleadings:** "Counsel is briefed to settle the enclosed
  draft statement of claim and to advise generally on evidence."

**L. Enclosures**

List every document physically or electronically enclosed, by tab number.

### 2. Statement of Claim Essentials

The statement of claim is the foundation of the plaintiff's case. It must
plead material facts — not evidence, not argument, and not legal submissions.

**A. Structure under the rules:**

The specific requirements vary by court rules. The UCPR (NSW) and the
Federal Court Rules 2011 both require:

1. **Parties:** full names, addresses for service. For companies, ACN.
   For partnerships, whether sued in the firm name.
2. **The claim:** a concise statement of the nature of the claim (e.g.,
   "The plaintiff claims damages for breach of contract").
3. **Material facts:** the facts that, if proved, establish each element
   of each cause of action. These must be pleaded with sufficient
   particularity to:
   - Define the issues for trial
   - Prevent the defendant from being taken by surprise
   - Enable the defendant to plead a meaningful defence
4. **Particulars:** where the rules require it (fraud, misrepresentation,
   breach of trust, wilful default, undue influence, special damage), the
   material facts must be particularised in greater detail. Particulars
   are not pleadings — they are the details that give content to the
   material facts.
5. **Relief:** the orders sought (damages, injunction, specific performance,
   declaration, costs, interest).

**B. What NOT to plead:**

- **Evidence:** "On 3 March 2026, John Smith sent an email to Jane Doe
  stating..." — this is evidence, not a material fact. The material fact
  is: "On or about 3 March 2026, the plaintiff accepted the defendant's
  offer."
- **Legal argument:** "The defendant's conduct was unconscionable within the
  meaning of s21 of the Australian Consumer Law..." — this is a conclusion
  of law. Plead the facts that make it unconscionable.
- **Inconsistent alternatives:** a plaintiff may plead alternative causes
  of action, but they must not be inconsistent on the facts. (Contradictory
  factual allegations may be struck out as embarrassing.)
- **Scandalous, frivolous, or vexatious matter:** pleadings that are
  abusive or otherwise improper will be struck out.

**C. Common causes of action — pleading checklist:**

**Breach of contract:**

- [ ] Existence of a contract (parties, date, whether oral/written/partly
  both, essential terms)
- [ ] The term(s) alleged to have been breached (express or implied)
- [ ] The conduct said to constitute the breach
- [ ] The date of the breach
- [ ] The loss or damage suffered
- [ ] Causation (the breach caused the loss)

**Negligence (tort):**

- [ ] Duty of care (relationship, established category or novel)
- [ ] Breach of duty (the specific conduct said to fall below the standard of
  care — Civil Liability Act provisions on breach, where applicable)
- [ ] Damage (the specific injury or loss)
- [ ] Causation (factual causation — "but for" — and scope of liability)
- [ ] Particulars of negligence: a numbered list of every specific act or
  omission said to constitute negligence

**Misleading or deceptive conduct (s18 ACL):**

- [ ] The conduct (what was said, done, or not said — the specific
  representation or conduct)
- [ ] When and where the conduct occurred
- [ ] Who made the representation / engaged in the conduct
- [ ] That the conduct was in trade or commerce
- [ ] That the conduct was misleading or deceptive or likely to mislead or
  deceive (and why — what was the misleading impression?)
- [ ] Reliance (the plaintiff relied on the conduct)
- [ ] Loss or damage caused by the reliance

**Defamation:**

- [ ] The matter complained of (identify the publication precisely — URL,
  date, page, time stamp)
- [ ] The imputations said to arise (each imputation pleaded separately)
- [ ] That the imputations are defamatory (tend to lower the plaintiff in
  the estimation of right-thinking members of the community)
- [ ] Publication (to at least one person other than the plaintiff)
- [ ] Identification (that the matter referred to the plaintiff)

**D. In the Federal Court:**

The Federal Court requires a **concise statement** (for some practice areas)
in addition to, or in place of, a traditional pleading. The concise statement
is a structured narrative that sets out the key facts, the legal basis for
the claim, and the relief sought — in a form accessible to the judge and the
other side. Check the FCA's Central Practice Note (CPN-1) for current
requirements.

### 3. Defence Essentials

The defence must respond to every allegation in the statement of claim. For
each paragraph:

- **Admit:** the allegation is true. An admission is binding and relieves
  the plaintiff of the need to prove that fact.
- **Deny:** the allegation is false. The defendant must state any different
  version of the facts on which they rely (a "positive" denial).
- **Not admit:** the defendant does not know and cannot reasonably ascertain
  whether the allegation is true or false. This puts the plaintiff to proof.
  Overuse of "not admit" where the defendant could reasonably ascertain the
  truth is improper.

**A. Affirmative defences:**

Any defence that goes beyond a bare denial must be specifically pleaded:

| Defence | What to Plead |
|---|---|
| Limitation of actions | The cause of action accrued on [date]; the limitation period expired on [date]; the proceeding is statute-barred |
| Contributory negligence | The specific act(s) or omission(s) of the plaintiff said to constitute contributory negligence; how they contributed to the damage |
| Proportionate liability | Identify the concurrent wrongdoer(s); their specific acts or omissions; that they are concurrent wrongdoers within the meaning of the legislation |
| Set-off | The amount of the set-off; the legal basis (equitable, statutory, or contractual); the connection to the plaintiff's claim |
| Release / accord and satisfaction | The agreement releasing the claim; the date; the terms |
| Estoppel | The representation or conduct; reliance; detriment |
| Illegality / ex turpi causa | The illegal conduct; how the plaintiff's claim relies on or arises from it |
| Volenti non fit injuria | The plaintiff's knowledge of the risk and voluntary assumption of it |
| Statutory defence | Cite the specific provision and the facts that engage it (e.g., s35 Defamation Act defences) |

**B. Cross-claim (counterclaim / set-off):**

If the defendant has a claim against the plaintiff, it should be pleaded as
a cross-claim in the same proceeding (not a separate proceeding). The
cross-claim is pleaded as if it were a statement of claim, with the same
requirements.

**Strategic considerations:**

- A cross-claim can change the costs calculus — if the defendant succeeds
  on the cross-claim even as the plaintiff partly succeeds on the claim,
  who "won" for costs purposes becomes complex.
- A cross-claim may add a limitation urgency for the defendant if the
  cross-claim has its own limitation clock.
- Consider whether a cross-claim against a third party is necessary
  (contribution, indemnity, proportionate liability).

**C. Reply:**

The plaintiff may file a reply responding to new matters raised in the
defence. A reply is not the place to introduce new causes of action —
those require leave to amend the statement of claim. A reply must not
raise matters that should have been in the statement of claim.

### 4. Affidavit vs Witness Statement

This is a critical distinction in Australian practice, and the rules differ
between the Federal Court and state Supreme Courts.

**A. Affidavit:**

- Sworn or affirmed evidence (oath or affirmation)
- The deponent swears or affirms that the contents are true
- Filed before the hearing (for interlocutory applications) or as
  evidence-in-chief at trial (in some jurisdictions)
- **Federal Court:** evidence-in-chief at trial is generally by affidavit
  (unless the court orders otherwise). The deponent attends for
  cross-examination.
- **State Supreme Courts (VIC, NSW):** evidence-in-chief may be by
  affidavit or by oral testimony, depending on the court's direction.
  Commercial Court practice increasingly favours affidavits.
- **Content rules for affidavits:**
  - Must be in the first person
  - Must state facts within the deponent's personal knowledge
  - Must identify the source of any information and belief
  - Must not contain argument, submission, or legal conclusions
  - Must not contain hearsay unless an exception applies (interlocutory
    applications may admit hearsay in some jurisdictions)
  - Exhibits must be identified and annexed (or tendered separately)

**B. Witness statement / outline of evidence:**

- Not sworn — a written statement of what the witness would say if called
  to give evidence
- May be ordered by the court instead of oral evidence-in-chief
- **State Supreme Courts:** witness statements are commonly used in the
  Commercial Court (VIC) and in specific lists
- The witness adopts the statement in the witness box and is then
  cross-examined
- Less formal than an affidavit, but same content rules apply
- The statement becomes the witness's evidence-in-chief

**C. Practical difference:**

- An affidavit is a sworn document. False statements constitute perjury
  (criminal offence). A witness statement, if not adopted on oath, does
  not carry the same criminal exposure — but false statements can still
  result in adverse costs orders and adverse credit findings.
- For interlocutory applications, affidavits are almost always required.
  The court needs sworn evidence to decide interlocutory relief.
- For trial, the choice between affidavit and witness statement is a
  strategic one. Affidavits are more solemn and carry more weight, but
  they can't be easily revised (amending a sworn affidavit requires leave
  and can damage credit). Witness statements can be refined up to the
  witness going into the box.

### 5. AGLC4 Citation Format

All legal citations in briefs must comply with the Australian Guide to
Legal Citation (4th edition). Key rules:

**Cases:**

- Reported: *Case Name* (Year) Volume Law Report Series Starting Page, Pinpoint.
  Example: *Esso Australia Resources Ltd v Commissioner of Taxation* (1999)
  201 CLR 49, 64 [45].
- Unreported / medium neutral: *Case Name* [Year] Unique Court Identifier
  Judgment Number, Pinpoint.
  Example: *Hazeldene's Chicken Farm Pty Ltd v Victorian WorkCover Authority*
  [2005] VSCA 298, [20]–[25].
- Always include AustLII or other open-access URLs.

**Legislation:**

- Commonwealth: *Competition and Consumer Act 2010* (Cth) sch 2
  ('*Australian Consumer Law*') s 18.
- State: *Civil Procedure Act 2010* (Vic) s 7.
- Include AustLII links.

**Secondary sources:**

- Books: Author, *Title* (Publisher, Edition, Year) Page.
- Journal articles: Author, 'Title' (Year) Volume Journal Name Starting Page, Pinpoint.

### 6. Without Prejudice Brief to Opposing Party

A "brief" to the opposing party is not a brief in the traditional sense —
it is a settlement communication structured to give the other side a clear
picture of your case, designed to encourage settlement.

**Structure:**

1. Marked: "WITHOUT PREJUDICE" or "WITHOUT PREJUDICE SAVE AS TO COSTS"
   (the latter if it may be relied on for costs — i.e., it's a Calderbank
   offer or the communication goes to the reasonableness of a party's
   conduct)
2. Summary of the claim — factual and legal basis (concise)
3. Identification of the key evidence (summary only — do not volunteer
   documents that aren't otherwise discoverable)
4. Identification of the weaknesses in the other side's case
5. Quantum analysis — how the claim is valued
6. Settlement proposal — specific terms, open for a specific period
7. Calderbank statement (if applicable): "This offer is made in accordance
   with the principles in Calderbank v Calderbank [1975] 3 All ER 333 and
   Hazeldene's Chicken Farm Pty Ltd v Victorian WorkCover Authority [2005]
   VSCA 298. If this offer is not accepted and the offeree does not obtain
   a judgment more favourable than this offer, this letter will be produced
   on the question of costs."

**Caution:** A without prejudice brief to the opposing party must not
overstate the case. Overstating the strength of a claim in a demand or
settlement communication may itself constitute misleading or deceptive
conduct under s18 of the ACL, exposing the solicitor and client to
additional liability. See `demand-au` for a detailed treatment of this
risk.

## Output Format

For a full brief to counsel, produce a structured document:

```markdown
## Brief to [Counsel / Solicitor] — [Client] v [Opposing Party]

[Cover sheet information]

### Index
[Tabs, descriptions, dates, page numbers]

### Chronology
| Date | Event | Source (Tab) |
|---|---|---|
| [Date] | [Event] | [Tab #] |

### Key Documents
| Tab | Document | Significance |
|---|---|---|
| [Tab #] | [Description] | [One-line summary] |

### Statement of Issues
1. [Issue 1 — framed as a question for advice briefs]
2. [Issue 2]

### Summary of Facts
[Narrative summary — 2–5 pages]

### Legal Analysis
**Issue 1: [Title]**
- Applicable principles: [legal framework]
- Application to facts: [analysis]
- Weaknesses and counter-arguments: [honest assessment]
- Authorities: [AGLC4 with AustLII links]

### Evidence Assessment
**Witnesses:**
| Witness | Expected Evidence | Credibility Issues | Proof Taken? |
|---|---|---|---|

**Documents:**
| Document | Authenticity | Admissibility | Weight |
|---|---|---|---|

### Orders Sought
1. [Order 1]
2. [Order 2]

### List of Authorities
**Cases:**
- [Case name] [citation] [AustLII link]

**Legislation:**
- [Act] [provisions] [AustLII link]

### Instructions
[Counsel is briefed to...]

### Enclosures
| Tab | Document |
|---|---|
| 1 | [Document description] |
```

## What This Skill Does Not Do

- It does not provide legal advice. The brief is a drafting tool for a
  solicitor or barrister to settle.
- It does not guarantee that pleadings will survive a strike-out
  application. Pleadings must be settled by a qualified practitioner
  who takes responsibility for their content.
- It does not conduct legal research. It identifies the legal issues and
  authorities known to be relevant, but comprehensive research may be
  required.
- It does not replace the solicitor's independent assessment of which
  facts to include, which to emphasise, and which to omit.
- It does not calculate quantum or damages. Those require specific
  instructions and often expert evidence.

## References

**Key cases (pleadings and case management):**

- *Aon Risk Services v ANU* [2009] HCA 27 — late amendments
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/27.html
- *Banque Commerciale SA (En Liqn) v Akhil Holdings Ltd* (1990) 169 CLR
  279 — pleadings define the issues
- *Dare v Pulham* (1982) 148 CLR 658 — material facts, not evidence
- *Port of Melbourne Authority v Anshun Pty Ltd* [1981] HCA 45 — Anshun
  estoppel
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1981/45.html

**Key cases (briefing and Calderbank):**

- *Hazeldene's Chicken Farm v VWA* [2005] VSCA 298 — Calderbank principles
  https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/vic/VSCA/2005/298.html
- *Calderbank v Calderbank* [1975] 3 All ER 333 — origin of the principle

**Legislation and court rules:**

- Federal Court Rules 2011: https://www.austlii.edu.au/au/legis/cth/consol_reg/fcr2011218/
- Federal Court Central Practice Note (CPN-1): https://www.fedcourt.gov.au/law-and-practice/practice-documents/practice-notes/cpn-1
- UCPR 2005 (NSW): https://www.austlii.edu.au/au/legis/nsw/consol_reg/ucpr2005305/
- Supreme Court (General Civil Procedure) Rules 2015 (Vic): https://www.austlii.edu.au/au/legis/vic/consol_reg/scgcpr2015586/
- Evidence Act 1995 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ea199580/
- Civil Procedure Act 2010 (Vic): https://www.austlii.edu.au/au/legis/vic/consol_act/cpa2010167/

**Citation guide:**

- AGLC4 (Melbourne University Law Review): https://law.unimelb.edu.au/mulr/aglc

**Related skills:**

- `matter-intake-au` — new matter triage, before briefing
- `demand-au` — letters of demand and statutory demands
- `litigation-risk-scan-au` — agent-side risk assessment scan
- `privilege-scan-au` — privileged document identification
