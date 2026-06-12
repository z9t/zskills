---
name: defamation-scan-au
description: >
  Agent-side defamation scan — run this against content before publication
  to identify defamation risks. Checks identification, imputations, available
  defences, and platform exposure. Operational scanner, not legal education.
  Load when user says "check this for defamation", "can I say this about
  someone", "is this going to get me sued."
argument-hint: "[paste the content to scan, name the subject(s)]"
---

# Defamation Scan — Pre-Publication (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential defamation risks under the
> Uniform Defamation Laws (Australia) but is not a substitute for
> professional legal advice. Defamation is highly fact-specific and
> Australian courts are among the most plaintiff-friendly in the world.
> If the content makes serious allegations against an identifiable person
> or company, have it reviewed by an Australian defamation solicitor
> before publication.
>
> I cannot be held liable for any loss or damage arising from reliance on
> this scan. Even if I express confidence in an assessment, that confidence
> is probabilistic. Defamation cases in Australia routinely cost hundreds
> of thousands of dollars and the publisher bears the burden of proving
> truth. The decision to publish is yours, and the liability is yours.

## What This Does

Scans content for defamation risks. Identify every statement that could
harm someone's reputation, check available defences, flag what needs to
be proved or removed. The human-facing `defamation-publishing-au` skill
explains the law. This skill flags the risks.

## Scan Protocol

### Step 1: Identify All Subjects

List every person, company, or entity that could be identified from the
content — even if not named:

- [ ] **Named persons** — anyone identified by name
- [ ] **Identifiable by description** — "the CEO of [company]", "a certain Sydney property developer", "the member for [electorate]"
- [ ] **Companies/brands** — companies can sue for defamation in Australia (trading corporations, but not government bodies)
- [ ] **Groups** — small groups where individuals could be identified. "The board of [company]" (identifiable members) is different from "politicians" (too large a group)
- [ ] **Deceased persons** — generally can't be defamed, but their estate can't sue (defamation is personal). However, statements about a deceased person that reflect on living relatives may create risk

For each subject, note: are they a public figure? (Doesn't matter legally in Australia — no public figure doctrine — but relevant for the "vibe" of whether they're likely to sue.)

### Step 2: Extract Every Potentially Defamatory Statement

For each subject, extract every statement that could:

- Lower them in the estimation of ordinary, reasonable people
- Cause them to be shunned or avoided
- Damage their reputation in their trade, business, or profession

Classify each as:

**🔴 SERIOUS — allegations of illegality, dishonesty, or moral turpitude**
- Accusations of criminal conduct
- Claims of fraud, theft, dishonesty, corruption
- Allegations of sexual misconduct
- Claims of professional incompetence or malpractice
- Accusations of racism, bigotry, or discrimination
- Statements that someone lied or deceived

**🟠 MODERATE — negative characterisation or professional criticism**
- Describing someone as incompetent, lazy, unprofessional
- Claims of poor business practices, mismanagement
- Negative reviews that go beyond personal experience to general claims
- Imputations of improper motive
- Statements suggesting someone is untrustworthy

**🟡 MILD — unfavourable but less damaging**
- Rude or dismissive characterisation
- Personal criticism not touching on honesty or competence
- Unflattering comparisons
- Sarcasm or mockery (can still be defamatory in Australia)

### Step 3: Defence Analysis

For each 🔴 or 🟠 statement, check possible defences:

**Truth / Justification (s25)**
- [ ] Can the publisher prove this is substantially true?
- [ ] Is there admissible evidence (documents, witnesses, records)?
- [ ] Would the evidence hold up on the balance of probabilities?
- If NO to any of these → flag as "truth defence not available"

**Honest Opinion (s31)**
- [ ] Is the statement clearly an expression of opinion (not fact)?
- [ ] Is it based on proper material — facts stated or notorious?
- [ ] Does it relate to a matter of public interest?
- If the statement reads as fact rather than opinion → the defence won't apply regardless

**Public Interest (s29A)**
- [ ] Does the matter concern an issue of public interest?
- [ ] Did the publisher reasonably believe publication was in the public interest?
- This is the newest and least tested defence — flag as uncertain even if it arguably applies

**Absolute Privilege (s27)**
- [ ] Is this a fair report of parliamentary or court proceedings?
- If reporting what was said in parliament or court → absolute privilege applies

**Qualified Privilege (s30)**
- [ ] Does the publisher have a duty to communicate this information?
- [ ] Does the recipient have a corresponding interest in receiving it?
- [ ] Is the publisher acting without malice?
- Common for: reference checks, complaints to regulators, community warnings

**Triviality (s33)**
- [ ] Is the publication so trivial the plaintiff suffered no harm?
- Rarely successful — don't rely on this unless the publication is genuinely de minimis

### Step 4: Serious Harm Assessment

Under the 2021 reforms, the plaintiff must show "serious harm" to reputation.

- [ ] How widely will this be published? (1 person ≠ 10,000 readers)
- [ ] Is the subject already of bad reputation? (harder to show incremental serious harm)
- [ ] Is this a one-off publication or part of a campaign?
- [ ] Will the subject likely see it? Are they likely to care?

**Note:** "serious harm" is a vibe test. Don't assume a statement is safe just because it seems mild. If it clearly harms reputation and has meaningful publication, assume the threshold is met and focus on defences.

### Step 5: Platform / Republication Risk

- [ ] Does the content include or reference user comments?
- [ ] Is the platform hosting user-generated content? → no s230 immunity in Australia
- [ ] Will the content be shared/screenshotted? → each share may be a new publication
- [ ] Is the content going to be updated over time? → the single publication rule is narrow

### Step 6: Jurisdiction Risk

- [ ] Is the content accessible in Australia? → Australian courts can hear the case (Dow Jones v Gutnick [2002] HCA 56)
- [ ] Is the subject Australian? → they can sue here even if you're overseas
- [ ] Could the plaintiff choose Australia for forum shopping? → Australia is the global destination for defamation forum shopping

## Output Format

```markdown
## Defamation Pre-Flight Scan

**Document:** [title / URL]
**Scanned:** [timestamp]

### Subjects Identified

| # | Subject | Public Figure? | Risk Level |
|---|---|---|---|
| 1 | [Name] | Yes/No (irrelevant in AU) | 🔴/🟠/🟡 |
| 2 | [Entity] | — | 🔴/🟠/🟡 |

### Defamatory Statements Found

**🔴 SERIOUS**

**[Subject]:** "[exact quote]"
- **Imputation:** what an ordinary reader would understand this to mean about the subject
- **Defences available:** Truth? ❌/✅ Honest opinion? ❌/✅ Public interest? ❌/✅
- **Evidence status:** can the publisher prove it? Yes/No/Partial
- **Action required:** [remove / rephrase / add factual basis / get legal advice]

**[Subject]:** "[exact quote]"
- [same structure]

**🟠 MODERATE**

[same structure for each statement]

**🟡 MILD**

[summary only unless multiple mild statements create a pattern]

### Defence Analysis Summary

| Statement | Truth (s25) | Honest Opinion (s31) | Public Interest (s29A) | Other |
|---|---|---|---|---|
| Statement 1 | ❌ No evidence | ✅ If rephrased as opinion | ✅ Arguable | — |
| Statement 2 | ❌ Cannot prove | ❌ Reads as fact | ❌ Private matter | — |

### Items Requiring Action

1. **[Statement X] — 🔴 Remove or rephrase**
   - Why: cannot prove truth, reads as fact not opinion, subject is identifiable
   - Options: (a) remove, (b) rephrase as honestly held opinion with stated facts, (c) get legal advice

2. **[Statement Y] — 🟠 Strengthen defences**
   - Why: honest opinion defence arguable but facts not clearly stated
   - Fix: add "In my view..." and state the facts the opinion is based on

### Platform Risk (if applicable)

- [ ] User comments moderated? → if not, flag
- [ ] Complaints/takedown process exists? → if not, flag
- [ ] Content might be shared/screenshotted? → flag repeat-publication risk

### Overall Assessment

[ ] Ready to publish — all 🔴 resolved, 🟠 accepted with mitigations
[ ] Publish with caveats — 🟠 items remain, risk acknowledged
[ ] Do not publish — 🔴 items cannot be resolved without legal advice

### If You Receive a Concerns Notice

- Do not ignore — 28 days to respond with offer to make amends
- Do not immediately unpublish (can look like admission — get advice first)
- An offer to make amends can include correction, apology, removal
- Get a defamation solicitor — this is not DIY territory
```

## Reference

- Human-facing skill: `defamation-publishing-au`
- Defamation Act 2005 (NSW) — model for uniform laws
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`

## Key Cases (AustLII)

- **Dow Jones v Gutnick** [2002] HCA 56 — Australian courts can hear defamation cases against foreign publishers if content is accessible here. "The place of publication is where the damage to reputation occurs." https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2002/56.html
- **Trkulja v Google** [2018] HCA 25 — Search engine results can constitute publication for defamation. Google liable as publisher of search snippets. https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2018/25.html
- **Defteros v Google** [2022] HCA 37 — Narrowed Trkulja. Google not liable as publisher of search results where it had no actual knowledge of defamatory content and acted reasonably. https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2022/37.html
- **Hockey v Fairfax** [2015] FCA 652 — "Serious harm" pre-reform case. Treasurer Joe Hockey sued over "Treasurer for Sale" headline. Awarded $200,000. Illustrates how defamation damages work for public figures. https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/2015/652.html
- **Cripps v Vakras** [2014] VSC 272 — Honest opinion defence. The opinion must be based on proper material and be recognisable as opinion, not fact. https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/vic/VSC/2014/272.html
