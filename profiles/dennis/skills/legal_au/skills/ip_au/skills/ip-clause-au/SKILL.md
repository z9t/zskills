---
name: ip-clause-au
description: >
  Australian IP clauses in commercial contracts — IP assignment, moral rights
  consent, background vs foreground IP, licence grants, IP warranties,
  indemnities, Crown use, improvement IP, open source interaction, and data
  ownership. Covers the critical difference between Australian and US IP
  ownership rules (no work-for-hire doctrine) and the Copyright Act s196
  writing requirement for assignments. Use when someone says "IP clause",
  "intellectual property clause", "who owns the IP", "IP assignment",
  "moral rights consent", "IP in commercial contract", or "background IP".
argument-hint: "[describe the transaction — consulting, software development, collaboration, employment — and any specific IP concerns]"
---

# IP Clauses in Commercial Contracts (Australia)

## Purpose

In Australia, who owns the IP created under a contract is not what most
people expect — especially if they have worked in the US. Australia does not
have a "work made for hire" doctrine. A contractor owns the IP they create
unless it is assigned in writing. A moral rights consent is required
separately from an IP assignment — moral rights cannot be assigned, only
consented to. And the Crown can use your IP without permission if it pays
compensation.

This skill explains the IP clauses that matter in Australian commercial
contracts — what they do, what they should say, and what happens if they are
missing.

**This is the human-facing skill.** It explains the law and what to look for.

## Load the Reference

Before giving advice, read:

1. `/Users/max/Code/vibelaw/au/reference/INTELLECTUAL_PROPERTY.md` — full IP
   reference including Copyright Act, moral rights, Key Differences from US
2. Copyright Act 1968 (Cth):
   https://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
3. Trade Marks Act 1995 (Cth):
   https://www.austlii.edu.au/au/legis/cth/consol_act/tma1995121/
4. Patents Act 1990 (Cth):
   https://www.austlii.edu.au/au/legis/cth/consol_act/pa1990121/

## ⚠️ Mandatory Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> information below is general education about Australian IP law in
> commercial contracts. IP ownership, assignment, and licensing clauses
> have significant commercial and legal consequences. Contracts that
> involve the creation or transfer of valuable IP should be drafted or
> reviewed by a qualified Australian IP solicitor. I cannot be held liable
> for any loss or damage arising from reliance on this information.

## The Framework

### 1. The Most Important Thing: No Work-for-Hire in Australia

This bears repeating because it is the single biggest gap between what
people think they own and what they actually own.

**In the United States**, under the "work made for hire" doctrine (17 USC
§101), IP created by an employee within the scope of their employment is
automatically owned by the employer — and, for certain commissioned works,
IP created by a contractor can be owned by the commissioning party if there
is a written work-for-hire agreement.

**In Australia**, there is no work-for-hire doctrine. The default rules are:

- **Employees:** IP created by an employee in the course of their employment
  is generally owned by the employer (Copyright Act s35(6) — copyright;
  common law — inventions). This is the only automatic transfer. But even
  for employees, having an express IP assignment in the employment contract
  is best practice to avoid arguments about the scope of employment.

- **Contractors and consultants:** IP created by a contractor belongs to
  **the contractor**, not the client — even if the client paid for the work,
  even if the client provided the brief, even if the client assumed they
  owned it. The contractor owns the IP unless there is a written assignment
  signed by the contractor. Paying money is not enough.

- **Commissioned works:** Copyright in certain commissioned works
  (photographs, portraits, engravings for valuable consideration — private
  or domestic purposes) may vest in the commissioner under s35(5) of the
  Copyright Act. But this is narrow and does not apply to software, designs,
  or most commercial IP.

**The practical consequence:** Every contract with a contractor,
consultant, freelancer, agency, or developer must include a written IP
assignment clause signed by the contractor. If it does not, the contractor
owns the IP. This is not a theoretical risk — it is the default position of
Australian law.

### 2. IP Assignment Clause — Copyright Act s196

Section 196 of the Copyright Act 1968 (Cth) governs the assignment of
copyright. The requirements are strict:

- **Must be in writing:** An oral assignment of copyright is ineffective.
  The agreement must be in writing.

- **Must be signed by the assignor:** The person transferring the copyright
  must sign the assignment document. The assignee's signature is not enough.
  Electronic signatures are generally valid under the Electronic Transactions
  Act 1999 (Cth), but a signed document must exist.

- **Must be for value (consideration):** While the Copyright Act s196 does
  not explicitly require consideration, general contract law does. The
  payment under the contract is usually sufficient — but an assignment
  without any payment may be challenged as a bare gift.

- **Present assignment of future IP:** A clause that says "the contractor
  hereby assigns to the client all IP created under this agreement" is a
  present assignment of future IP. At common law, equity treats this as an
  agreement to assign — when the IP comes into existence, it automatically
  vests in the assignee. This is the standard approach in Australian
  contracts and is generally effective.

- **Deed vs agreement:** An IP assignment executed as a deed does not
  require consideration and is effective immediately on delivery. This is
  a belt-and-suspenders approach — the assignment is enforceable even if
  the payment obligation fails.

**What a good IP assignment clause should say:**

> The Contractor hereby assigns to the Client absolutely and forever all
> right, title, and interest (including all Intellectual Property Rights)
> in and to all Works, Materials, and Deliverables created by the
> Contractor (whether alone or jointly) in the course of providing the
> Services under this Agreement. The Contractor must do all things
> reasonably necessary (including executing further documents) to give
> effect to this assignment.

**Watch for:** Clauses that say "the Contractor agrees to assign" (future
tense) rather than "hereby assigns" (present tense). An agreement to assign
in the future is a contract that can be specifically enforced, but it does
not itself transfer the IP — a further document is needed. Australian
courts will generally enforce an agreement to assign, but a present
assignment is cleaner.

### 3. Moral Rights Consent — A Separate and Critical Clause

Moral rights are personal (non-economic) rights held by the author of a
work. Under Part IX of the Copyright Act 1968, moral rights are:

- **Non-assignable:** Section 195AN says moral rights cannot be assigned.
  They belong to the author forever, even if the copyright has been sold.
  An IP assignment clause is not enough — it transfers the economic rights
  (copyright) but not the moral rights.

- **The three moral rights:**
  1. **Right of attribution** (s193): The author must be identified as the
     author. This means you cannot use a contractor's work and pretend it
     was created by someone else (unless the author consents).
  2. **Right against false attribution** (s195AC): No one can falsely
     attribute the work to the author.
  3. **Right of integrity** (s195AI): The work must not be subjected to
     derogatory treatment — material distortion, mutilation, or alteration
     that is prejudicial to the author's honour or reputation.

- **Consent is possible:** Section 195AW allows an author to consent to
  acts that would otherwise infringe their moral rights. The consent:

  - Must be in writing
  - Must specify the act or class of acts consented to
  - May be given for existing works or future works
  - May be conditional (e.g., "consent to modification provided the author
    is consulted")
  - Can be withdrawn at any time (s195AX) — though the withdrawal is only
    effective for future acts, not past ones

**What a good moral rights consent clause should say:**

> The Contractor consents to the Client (and its licensees, assignees, and
> successors in title) doing any act or omitting to do any act that would
> otherwise infringe the Contractor's moral rights in the Works, including
> (without limitation):
> (a) using, reproducing, adapting, or modifying the Works without
>     attribution to the Contractor;
> (b) combining the Works with other works; and
> (c) making any alterations, additions, or deletions to the Works,
> notwithstanding that such acts may constitute derogatory treatment.

**Why this matters in practice:** Without a moral rights consent, the
author can:

- Demand to be credited on every use of the work (attribution right)
- Object to modifications, updates, or adaptations of the work (integrity
  right) — including routine software updates, rebranding, or translations
- Object to the work being used in a context they consider derogatory

For software development, graphic design, content creation, and branding
projects, a moral rights consent is essential. The client needs the freedom
to modify, update, and use the work without ongoing obligations to the
original author.

**Practical considerations:**

- Some authors (particularly in creative industries) are reluctant to give
  broad moral rights consents. Consider negotiating a narrower consent
  (e.g., consent to modifications for specified purposes only, with a
  consultation requirement).
- For employees, moral rights are still held by the employee. The
  employment contract should include a moral rights consent.
- For government contracts, the Commonwealth and state governments have
  specific policies on how moral rights are handled — typically requiring
  comprehensive consents.

### 4. Background IP vs Foreground IP

This is a fundamental distinction in IP-intensive contracts:

- **Background IP:** IP that a party brings to the project — pre-existing
  IP created before the contract, or created independently of the contract.

- **Foreground IP:** IP created in the course of performing the contract.

**Why the distinction matters:**

- Background IP should remain with the party that brought it. The other
  party gets a licence to use it — but only to the extent needed for the
  project.

- Foreground IP should be assigned to the party paying for the work
  (usually the client), or jointly owned if the project is collaborative.

- If background IP is not addressed, the party providing services may
  inadvertently assign their pre-existing IP to the client. Conversely,
  if the licence for background IP is too narrow, the client may not be
  able to use the deliverables (e.g., software that incorporates a
  pre-existing library).

**What a good background IP clause should say:**

> Each party retains ownership of its Background IP. The Contractor grants
> to the Client a non-exclusive, perpetual, irrevocable, royalty-free,
> worldwide licence to use the Contractor's Background IP to the extent
> incorporated into, or necessary for the use of, the Works and
> Deliverables.

**What a good foreground IP clause should say:**

> All Foreground IP created by the Contractor in performing the Services
> vests in the Client on creation. The Contractor hereby assigns all
> Foreground IP to the Client. [Combine with the assignment clause above.]

### 5. Licence Grants

Where IP is not assigned but licensed, the licence clause defines the scope
of permitted use. Key dimensions of a licence grant:

| Dimension | Options | Commercial Impact |
|---|---|---|
| **Exclusivity** | Exclusive vs non-exclusive vs sole | Exclusive: only the licensee can use. Non-exclusive: licensor can license to others. Sole: licensor and licensee can use, but licensor cannot license others. |
| **Territory** | Australia only vs worldwide vs specified countries | Worldwide licences are common in tech. Geographic restrictions matter for franchises, distribution, and media rights. |
| **Term** | Perpetual vs fixed term vs coterminous with contract | Perpetual licences are common for software and content. Fixed term licences are common for patents and trade marks. |
| **Sub-licensable** | Yes vs no vs limited | Yes allows the licensee to grant further licences (important for SaaS platforms that serve end users). |
| **Transferable** | Yes vs no vs on notice | Transferability matters on exit — can the licence be sold or assigned? |
| **Royalty** | Fixed fee vs revenue share vs per-unit vs royalty-free | Revenue share aligns incentives. Fixed fee provides certainty. Per-unit suits manufacturing and distribution. |
| **Field of use** | All fields vs specified fields | Limits the licence to a particular industry or application (e.g., "for automotive use only"). |

**AU-specific considerations:**

- The licence should be in writing if it is exclusive — an exclusive
  licensee has standing to sue for infringement (Copyright Act s119,
  Trade Marks Act s26, Patents Act s120), and this requires a written
  licence.
- Implied licences exist at common law (e.g., a contractor has an implied
  licence to use their own tools and pre-existing materials in performing
  the work) — but do not rely on implied licences. Express them.

### 6. IP Warranties

IP warranties are the seller's/contractor's promises about the IP they are
providing or creating. Standard IP warranties include:

- **Originality:** The IP is original and does not infringe the IP rights
  of any third party. This is the most important warranty — if the
  contractor copied someone else's code or design, the client is exposed to
  infringement claims.
- **Non-infringement:** The use of the deliverables by the client in the
  manner contemplated will not infringe third-party IP rights.
- **No encumbrances:** The IP is free of liens, security interests, or
  exclusive licences to third parties that would prevent assignment.
- **Moral rights:** All authors have provided moral rights consents
  sufficient for the client's intended use.
- **Open source:** Any open source components have been disclosed, and
  their licence terms are compatible with the commercial use of the
  deliverables.

**AU-specific considerations:**

- The ACL (Australian Consumer Law) may superimpose consumer guarantees
  on top of contractual warranties, particularly where the client acquires
  goods or services under $100,000 or of a kind ordinarily acquired for
  personal, domestic, or household use. The ACL guarantees cannot be
  excluded by contract (s64 ACL).

### 7. IP Indemnities

An IP indemnity allocates the risk of third-party IP infringement claims.

**The standard position:** The party creating or providing the IP (the
contractor/licensor) indemnifies the client against third-party claims that
the deliverables infringe third-party IP rights.

**Key terms of an IP indemnity:**

- **Scope:** Does it cover only infringement of Australian IP rights, or
  worldwide IP rights? Worldwide is broader and more expensive to underwrite.
- **Caps:** Is the indemnity capped (at fees paid, at a multiple of fees,
  at insurance limits) or uncapped?
- **Carveouts:** What is excluded?
  - Infringement caused by the client modifying the deliverables
  - Infringement caused by the client combining the deliverables with
    third-party products
  - Infringement caused by the client using the deliverables in a manner
    not contemplated by the agreement
  - Infringement of IP in materials provided by the client
- **Control of defence:** Who controls the defence and settlement of an
  infringement claim? The indemnifying party should have control — but
  the indemnified party needs the right to be consulted and to retain
  separate counsel at its own cost.
- **Mitigation obligations:** If an infringement claim is made or threatened,
  the indemnifying party should have the right to:
  - Procure the right to continue using the deliverables
  - Modify the deliverables so they are non-infringing
  - Replace the deliverables with functionally equivalent non-infringing
    deliverables
  - Terminate and refund (last resort)

**AU-specific considerations:**

- Proportionate liability legislation in most Australian states applies to
  claims for economic loss arising from a failure to take reasonable care.
  This may reduce the indemnifying party's liability to its proportionate
  share of the loss, even if the indemnity says "indemnify for all loss."
- Costs follow the event in Australian litigation (loser pays). This
  increases the commercial risk of IP litigation — a weak infringement
  defence that fails means paying both sides' costs.

### 8. Crown Use — A Uniquely Australian Risk

The Crown (Commonwealth and state governments) has statutory rights to use
IP without the owner's consent — provided it pays compensation.

- **Copyright Act s183:** The Crown (or a person authorised by the Crown)
  may do any act comprised in copyright without the copyright owner's
  consent for the services of the Crown. The owner is entitled to
  compensation — either as agreed or as determined by the Copyright
  Tribunal.

- **Patents Act s163:** The Crown may exploit a patented invention without
  the patentee's consent for the services of the Crown. The patentee is
  entitled to compensation.

- **Designs Act:** Similar Crown use provisions exist.

- **Trade marks:** Crown use provisions for trade marks are narrower and
  less commonly invoked.

**Practical implications:**

- If you are contracting with a government entity, the Crown use provisions
  create a statutory overlay on your IP rights. The government can use your
  IP without permission — they just have to pay.
- If your IP is valuable and you are selling to the government, address
  Crown use in the contract — you can agree the compensation mechanism
  upfront rather than relying on the statutory default.

### 9. Improvement IP — Who Owns Derivative Works?

When a licensee improves the licensed IP, who owns the improvement? This is
a common battleground in technology licensing.

**Standard approaches:**

- **Licensor owns improvements (grant-back):** The licensee must assign any
  improvements back to the licensor. This preserves the licensor's control
  over the IP ecosystem but may deter the licensee from investing in
  improvements.
- **Licensee owns improvements:** The licensee owns what it creates. The
  licensor gets a non-exclusive licence to use the improvements. This
  incentivises the licensee to improve the product.
- **Joint ownership:** Both parties own the improvements. This sounds fair
  but creates practical problems — each joint owner can exploit the IP
  without accounting to the other, but cannot assign or exclusively
  license it without the other's consent (Copyright Act s176, Patents Act
  s19).

**AU-specific considerations:**

- Joint ownership of IP is problematic under Australian law. Unlike some
  jurisdictions, there is no default duty for one joint owner to account
  to the other for profits from exploiting the jointly owned IP. Each
  joint owner can independently exploit the IP and keep all the profits.
  This can lead to the perverse outcome that two competitors are both
  exploiting the same IP with no obligation to share revenue.
- If joint ownership is unavoidable, include a detailed joint ownership
  agreement specifying:
  - How exploitation decisions are made
  - How revenue is shared
  - How enforcement actions are funded and proceeds distributed
  - What happens on exit (one party sells its share)

### 10. Open Source Interaction — GPL Contamination Risk

If the deliverables include or interact with open source software, the
open source licence may impose conditions on the entire project.

**The key risk — copyleft licences (GPL):**

- The GNU General Public License (GPL) is a "copyleft" licence. If GPL code
  is incorporated into a proprietary product, the entire product may need
  to be licensed under the GPL — meaning the source code must be made
  publicly available and anyone can copy, modify, and distribute it.
- This is the "contamination" or "viral" effect. It applies differently
  depending on the GPL version:
  - **GPLv2:** The trigger is "distribution". If you distribute a product
    containing GPLv2 code, you must make the source available.
  - **GPLv3:** Broader trigger. Also catches SaaS/network use in some
    circumstances (AGPLv3 specifically catches SaaS).
  - **LGPL:** Lesser GPL — allows linking without contamination. More
    permissive.
  - **MIT, BSD, Apache:** Permissive licences — no contamination risk.
    You can incorporate these into proprietary products freely.

**What a good open source clause should say:**

> The Contractor warrants that no Deliverable incorporates any open source
> software licensed under the GNU General Public License (GPL) or any
> other copyleft licence that would require the Client to disclose, license,
> or distribute the source code of the Client's proprietary software. The
> Contractor must disclose in writing all open source components included
> in the Deliverables, including the applicable licence and version.

**Practical advice:** If your developers use open source components (and
most do), require them to maintain a Bill of Materials (BOM) listing all
open source components, their licences, and their versions. Review this
BOM for copyleft contamination before product launch.

### 11. Data Ownership

Data is not IP per se, but it is often addressed in the same clause as IP
because commercial contracts treat data as a valuable intangible asset.

**Key questions for data ownership:**

- Who owns the data created or collected during the engagement?
- If the contractor processes client data (e.g., a SaaS provider), the
  client should own the data. The contractor gets a licence to use it for
  the purpose of providing the services.
- If the engagement generates new datasets (e.g., market research,
  analytics, training data for AI models), who owns them?

**Copyright in data compilations:**

- Under Australian copyright law, a compilation of data may attract
  copyright as a literary work if it involves sufficient independent
  intellectual effort in selection, arrangement, or presentation (IceTV
  Pty Ltd v Nine Network Australia Pty Ltd [2009] HCA 14).
- The "sweat of the brow" doctrine (copyright based on labour and expense
  alone) was rejected by the High Court in IceTV. Mere collection of
  facts is not enough — there must be creative choices in selection or
  arrangement.
- Database-specific protection: Australia does not have a sui generis
  database right like the EU Database Directive. Protection is through
  copyright (for the compilation) and contract (for access and use
  restrictions).

**Practical advice:** Address data ownership explicitly. Do not assume
that an IP clause covers data. A separate clause that says "the Client owns
all data generated in the course of this engagement" is simple and effective.

## Output Format

```markdown
## IP Clause Assessment: [Contract / Engagement Title]

[Disclaimer — always include]

### Executive Summary
[Brief overview of the IP arrangements in the contract — who owns what, what
licences are granted, and whether there are any gaps]

### IP Ownership Table

| Category | Owner | Basis | Risk |
|---|---|---|---|
| Background IP — Client | Client | Retained | [None / Low / Medium / High] |
| Background IP — Contractor | Contractor | Retained (licence to Client) | [None / Low / Medium / High] |
| Foreground IP | [Client / Contractor / Joint] | [Assignment / Implied / Joint creation] | [None / Low / Medium / High] |
| Data | [Client / Contractor / Not addressed] | [Express clause / Not addressed] | [None / Low / Medium / High] |

### Key Issues

**1. [Issue — e.g., No written IP assignment]**
- Clause: [reference]
- Risk: [What IP is not assigned and who owns it by default]
- **Impact:** [commercial consequence]
- **Recommended fix:** [specific clause language or action]

### Moral Rights Assessment
- [Has moral rights consent been given? In writing?]
- [Does it cover the specific acts the client needs?]
- [Is the consent sufficiently broad for the commercial use?]
- Risk: [None / Low / Medium / High]

### Open Source Scan
- [Are open source components disclosed?]
- [Any copyleft licences (GPL, AGPL)?]
- [Is there a contamination risk to the client's proprietary code?]
- Risk: [None / Low / Medium / High]

### Crown Use Exposure
- [Is the client a government entity?]
- [If yes — is Crown use addressed in the contract?]
- [Compensation mechanism: agreed or left to statutory default?]

### Recommendations
1. [Specific action — add assignment clause, obtain moral rights consent, etc.]
2. [Specific action — restrict open source use, address data ownership, etc.]
```

## References

- Copyright Act 1968 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- Trade Marks Act 1995 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/tma1995121/
- Patents Act 1990 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1990121/
- Designs Act 2003 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/da200399/
- IceTV Pty Ltd v Nine Network Australia Pty Ltd [2009] HCA 14: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html
- `/Users/max/Code/vibelaw/au/reference/INTELLECTUAL_PROPERTY.md` — full IP reference
