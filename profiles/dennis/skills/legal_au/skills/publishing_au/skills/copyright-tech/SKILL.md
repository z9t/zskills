---
name: copyright-tech-au
description: >
  Australian copyright law for technology and software — with US comparison.
  Covers code copyright, API protection, open source licensing under AU law,
  moral rights for developers, AI-generated code, platform liability, and
  practical differences between AU fair dealing and US fair use. For
  Australian developers, startup founders, and tech publishers.
argument-hint: "[describe the software/tech copyright question]"
---

# Australian Copyright for Tech & Software
## (With US Comparison)

## ⚠️ Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister. The
> information below is general legal education about Australian copyright
> law as it applies to technology and software. If your matter involves
> litigation, significant IP value, or enforcement action, speak to an
> Australian IP solicitor. I cannot be held liable for any loss or damage
> arising from reliance on this information.

---

## The Single Biggest Difference: Fair Dealing vs Fair Use

| | Australia | United States |
|---|---|---|
| **Doctrine** | Fair dealing | Fair use |
| **Statute** | Copyright Act 1968 (Cth) ss40–43, 103A–103C | 17 USC §107 |
| **Approach** | Closed list — 5 specific purposes only | Open-ended — 4 non-exclusive factors |
| **Purposes** | Research or study, criticism or review, parody or satire, reporting news, legal advice | Any purpose can be fair — courts weigh factors |
| **Flexibility** | Rigid. If your use isn't one of the 5 purposes, fair dealing can't apply. | Flexible. New purposes (search engines, text mining, memes) can qualify. |
| **AI training** | Unclear — doesn't fit any of the 5 purposes cleanly. Likely requires licence. | Arguable — Google Books (2015) found transformative use fair. AI training cases ongoing. |
| **Code copying** | Research or study may cover learning from code. Criticism/review may cover code review. Parody/satire may cover parody code. Everything else: licence or permission needed. | Much broader. Interoperability, reverse engineering for compatibility (Sega v Accolade, 1992), and transformative uses of APIs all potentially fair use. |
| **Commercial use** | Weighs against but doesn't automatically disqualify for the 5 purposes | Weighs against but doesn't automatically disqualify |
| **Market impact** | Not a formal factor | Fourth factor — often decisive |

**Bottom line for Australian devs:** Fair dealing is narrow. If you're
copying code for a purpose that isn't research, criticism, parody, news,
or legal advice — you likely need a licence. The US "fair use" defence
doesn't exist here.

### Case Law: Fair Dealing in the Digital Age

- **Copyright Agency v NSW** [2007] FCA — government department copying
  was not fair dealing. Shows how strictly the purposes are read.
- **Pokémon Company International v Redbubble** [2017] FCA — fan art on
  Redbubble was infringement. No fair dealing purpose covered it.
- **No Australian equivalent of Google Books** — that transformative use
  would almost certainly fail under AU fair dealing.

---

## Software Copyright: What's Protected

### Australia

**Copyright Act 1968 (Cth):**
- **Computer programs** are "literary works" — s10(1) definition
- Source code and object code are both protected
- **Compilation copyright** may exist in the structure, sequence, and
  organisation of a program
- Copyright is automatic — no registration needed
- **Term:** life of author + 70 years
- **Moral rights:** right of attribution, right against false attribution,
  right of integrity (no derogatory treatment). These are personal,
  non-assignable, and last for the copyright term.

### US Comparison

- Computer programs are "literary works" under 17 USC §101
- **Registration** is needed before suing for infringement (unlike AU)
- Copyright Office accepts source code deposits (with trade secret redaction)
- **Term:** life of author + 70 years (post-1978 works)
- **Moral rights:** Very limited in the US — mostly just visual art (VARA
  1990). Code and software generally don't have moral rights protection.
- **Work made for hire** doctrine is broader than AU employment exceptions.

---

## APIs and Copyright: The Oracle v Google Divide

### The US Position (Oracle v Google, 2021)

- US Supreme Court held Google's copying of Java API declaring code was
  **fair use** (6–2 decision)
- The Court assumed without deciding that APIs are copyrightable
- The decision was specific to Google's use — reimplementation for a new
  platform with only the minimal code needed
- **Not a blanket ruling that APIs are uncopyrightable**

### The Australian Position

- **No Australian case directly on API copyright**
- The Federal Court would consider Oracle v Google persuasive but not binding
- Australian courts have not adopted the US "merger doctrine" (where idea
  and expression merge, no copyright protection) to the same extent
- **Data Access Corporation v Powerflex Services** [1999] HCA 49 — High
  Court considered compression tables in a computer program. Found that a
  single word ("Repair") as a command was not a literary work but that
  a table of words forming a "compression language" was protected.
- **Implication:** Australian courts would likely protect API structure
  if it shows sufficient originality in selection and arrangement. A single
  function name — probably not. A full API with naming conventions and
  parameter structures — probably yes.

**Practical guidance:** Don't assume Oracle v Google applies in Australia.
If you're reimplementing an API, get Australian legal advice.

---

## Open Source Licensing Under Australian Law

Australian courts have not extensively tested open source licences, but
the contractual analysis framework exists.

- **GPL enforcement:** Not tested in Australian courts. Would likely be
  enforced as a contract (offer, acceptance, consideration) or through
  copyright infringement if the licence is breached and therefore
  terminated.
- **MIT/BSD/Apache:** Straightforward permissive licences — likely
  enforceable as bare licences or contracts.
- **Contributor agreements:** CLA (Contributor Licence Agreement) /
  CAA (Copyright Assignment Agreement) enforceable under Australian
  contract law.
- **Moral rights and open source:** An Australian developer always retains
  moral rights even when contributing under a permissive licence. The right
  of attribution means you can demand to be credited. You cannot waive
  moral rights entirely under Australian law (you can consent to specific
  acts but not blanket-waive).
- **Patent grants:** Some licences (Apache 2.0) include express patent
  grants. Australian courts would likely enforce these as contractual
  terms.

---

## AI-Generated Code: The Emerging Frontier

### Australia

- **No specific legislation** on AI-generated works yet
- Copyright requires a **human author** — IceTV v Nine Network [2009] HCA 14
  confirmed that copyright protects "independent intellectual effort" by
  a human author
- **AI-assisted code:** If a human developer makes creative choices in
  selecting, arranging, or editing AI output, they may be the author of
  the resulting compilation or adaptation
- **Fully AI-generated code (no human input beyond the prompt):**
  Probably not protected by copyright in Australia
- **Training data copyright:** The status of AI models trained on
  copyrighted code is unsettled. The 5 fair dealing purposes don't
  obviously cover ML training.
- **Copyright Agency** and **APRA AMCOS** are actively monitoring this space

### US Comparison

- US Copyright Office guidance (March 2023): AI-generated works not
  registrable without sufficient human authorship
- Some cases challenging AI training as fair use are ongoing (GitHub
  Copilot class action, Getty v Stability AI)
- The US fair use doctrine gives AI companies a stronger defensive
  argument than anything available under AU fair dealing

---

## Platform Liability for User-Uploaded Code

| | Australia | United States |
|---|---|---|
| **Safe harbour** | Limited — no s230 equivalent. The 2024 defamation reforms introduced a narrow digital platform defence (s31A) but it doesn't cover copyright. | s230 Communications Decency Act — broad immunity for third-party content |
| **Copyright safe harbour** | Copyright Act ss116AA–116AJ — limited to carriage service providers (ISPs). Does NOT cover platforms like GitHub, GitLab, or app stores. | DMCA §512(c) — notice-and-takedown safe harbour for online service providers |
| **GitHub/GitLab exposure** | Potentially liable for infringing user repos if they fail to act on a takedown notice. No DMCA-style safe harbour. | DMCA safe harbour applies if they follow notice-and-takedown |
| **Takedown procedure** | No statutory notice-and-takedown. Rights holders send a letter of demand. Platforms respond to avoid authorisation liability. | DMCA notice-and-takedown is a statutory process with counter-notice provisions |

**Practical implication:** Australian platforms hosting user code have
more legal exposure than their US counterparts. Terms of service must
include robust IP indemnities and takedown procedures.

---

## Practical Cheat Sheet: What an Australian Dev Can (Probably) Do

| Activity | AU Position | Risk |
|---|---|---|
| **Read source code to learn** | Fair dealing — research or study (s40) | 🟢 Low — if genuinely for study |
| **Copy a few lines for interoperability** | Not covered by any fair dealing purpose. Need licence or compatible open source terms. | 🟡 Medium — unless the lines are trivial/functional |
| **Fork an MIT-licensed project** | Licence grants permission. Attribution is a licence condition AND a moral right. | 🟢 Low |
| **Fork a GPL project, keep it closed** | Licence breach → copyright infringement. | 🔴 High |
| **Reimplement an API from documentation** | Uncertain. Oracle v Google is US only, not binding here. | 🟡 Medium — get advice |
| **Use AI (Copilot, ChatGPT) to generate code** | Authorship unclear. Copilot's training on public repos may raise copyright questions under AU law. | 🟡 Medium — unsettled |
| **Scrape a website and republish content** | Copyright infringement unless fair dealing purpose applies (news reporting? criticism?). | 🔴 High — get permission |
| **Decompile for interoperability** | Copyright Act s47D — limited exception for interoperability. Must be necessary, must not have been able to get info elsewhere, and the info must not be used for a competing product. | 🟡 Medium — read s47D carefully |
| **Use Stack Overflow code in a commercial product** | Stack Overflow code is CC-BY-SA. Attribution required. Share-alike may require your code to be CC-BY-SA too (contentious). | 🟡 Medium |
| **Publish a code review of someone's proprietary code** | Fair dealing — criticism or review (s41). Must be genuine review, with attribution. | 🟢 Low |

---

## Key Sources

- Copyright Act 1968 (Cth): http://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- IceTV v Nine Network [2009] HCA 14: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html
- Data Access v Powerflex [1999] HCA 49: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1999/49.html
- Oracle v Google, 141 S.Ct. 1183 (2021): US Supreme Court — persuasive but not binding
- Australian Copyright Council: https://www.copyright.org.au
- Australian Law Reform Commission, Copyright and the Digital Economy (2014)
- DMCA §512: 17 USC §512
- s230 CDA: 47 USC §230
