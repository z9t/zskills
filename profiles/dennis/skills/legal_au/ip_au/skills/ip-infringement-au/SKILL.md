---
name: ip-infringement-au
description: >
  Australian IP infringement assessment — copyright (Copyright Act s36,
  fair dealing defences), trade marks (TM Act s120, deceptively similar),
  patents (Patents Act s117), designs, passing off, and ACL s18 overlap.
  Use when someone says "is this infringing", "IP infringement check",
  "copyright breach", "trade mark conflict", "patent infringement".
argument-hint: "[describe the IP right and the allegedly infringing conduct — what IP, who owns it, what the other party is doing]"
---

# IP Infringement Assessment (Australia)

## Purpose

Determining whether conduct infringes Australian IP rights. Different tests
for copyright (substantial part, fair dealing), trade marks (deceptively
similar, same goods/services), patents (claims construction), and designs.

## Load the Reference

`/Users/max/Code/vibelaw/au/reference/INTELLECTUAL_PROPERTY.md`

## ⚠️ Mandatory Disclaimer

> This is not legal advice. IP infringement is highly fact-specific. Groundless
> threats of infringement proceedings can expose the threatener to liability
> (TM Act s129, Patents Act s128). Brief an IP solicitor before sending
> demands or commencing proceedings.

## Copyright Infringement (Copyright Act 1968)

**The test (s36):** Has the defendant, without the copyright owner's licence:
- Reproduced the work in material form?
- Published the work?
- Performed the work in public?
- Communicated the work to the public?
- Made an adaptation of the work?

AND: Is what was taken a **substantial part** of the work?

### Substantial Part Test

Not about quantity — about **quality**. Is what was taken distinctive,
important, or essential to the original work?

| Taken | Likely Substantial? |
|---|---|
| A few bars of a distinctive melody | Yes — quality, not quantity |
| A headline from a news article | Unlikely — too short, unoriginal |
| A paragraph that captures the essence | Possibly — depends on originality |
| The structure and arrangement of a database | Possibly — skill and labour in compilation |
| Facts and ideas (not expression) | No — copyright protects expression, not ideas |

**Key case:** *IceTV Pty Ltd v Nine Network Australia Pty Ltd* [2009] HCA 14 —
copyright protects the particular form of expression, not the underlying facts
or ideas. Phone directories, TV guides: only the particular expression is protected.

### Fair Dealing Defences (ss40-43)

Five specific purposes — no general "fair use" defence in Australia:

| Defence | Section | Applies To |
|---|---|---|
| Research or study | s40 | Copying for personal research. Quantity limits: 10% or one chapter of a book, one article from a periodical |
| Criticism or review | s41 | Must genuinely engage with the work. Acknowledgement of source required |
| Parody or satire | s41A | New in 2006. Must be recognisable as parody/satire. No source acknowledgement required |
| Reporting news | s42 | Must be in a newspaper, magazine, or similar periodical (or broadcast). Source acknowledgement required |
| Legal advice / judicial proceedings | s43 | Court documents, legal advice, etc. |

**Fair dealing factors:** purpose and character, nature of work, possibility of
obtaining work within reasonable time, effect on potential market, amount taken
in relation to whole.

## Trade Mark Infringement (Trade Marks Act 1995)

**The test (s120):** Has the defendant used, as a trade mark, a sign that is:
- **Substantially identical with** OR **deceptively similar to** the registered trade mark; AND
- In relation to goods/services that are **the same as** OR **of the same description as** OR **closely related** to those covered by the registration?

### Deceptively Similar Test

Would a person of ordinary intelligence and memory, with imperfect recollection,
be caused to wonder whether the two marks might come from the same source?
- Compare the marks as wholes — not side by side
- Consider the impression based on recollection
- Consider the idea conveyed, not just visual/aural similarity
- Common elements matter less if they're descriptive

**Key case:** *Shell Co of Australia v Esso Standard Oil* [1963] HCA 66

### Defences (s122)

| Defence | Detail |
|---|---|
| Good faith use of own name | Must genuinely be the defendant's name/business name |
| Descriptive use | Using words to describe goods, not as a trade mark |
| Comparative advertising | "Our product is better than Brand X" — OK if truthful |
| Prior continuous use | Used before the registration date |
| Parallel imports | s123 — goods put on Australian market by TM owner |

## Patent Infringement (Patents Act 1990)

**The test (s117):** A person infringes a patent if they, without the patentee's
authorisation, exploit the invention. "Exploit" means:
- For a product patent: make, hire, sell, otherwise dispose of, use, import, or keep for these purposes
- For a method patent: use the method or process

The alleged infringement must fall within the **claims** of the patent as
properly construed. Claims define the scope of the monopoly.

### Contributory Infringement (s117(2))

Supplying a product whose only reasonable use would infringe a patent is
itself infringement if the supplier had reason to believe the product
would be put to that use.

## Passing Off (Common Law)

**The test:** Reputation + Misrepresentation + Damage
1. Does the plaintiff have a reputation in the get-up, name, or mark?
2. Has the defendant made a misrepresentation likely to deceive consumers?
3. Has the plaintiff suffered damage (or is damage likely)?

Passing off overlaps with ACL s18 (misleading or deceptive conduct) — both
can be pleaded. Passing off requires reputation; s18 does not.

## Remedies

| Remedy | Available For |
|---|---|
| Injunction (interlocutory/final) | All IP types |
| Damages | All IP types. Compensatory — no punitive |
| Account of profits | All IP types. Defendant's profits, not plaintiff's loss |
| Delivery up / destruction | Infringing goods |
| Anton Piller (search order) | Preserving evidence at risk of destruction |
| Mareva (freezing order) | Preventing dissipation of assets |
| Corrective advertising | Trade mark (s126), ACL (s246) |

## Limitation Periods

Generally 6 years from the date of infringement (or from when the plaintiff
knew or ought to have known in some cases).

## Output Format

```markdown
## IP Infringement Assessment

**IP Right:** [copyright / trade mark / patent / design]
**Owner:** [name]
**Alleged infringer:** [name]
**Conduct:** [description of the allegedly infringing conduct]

### Infringement Analysis

**Copyright:**
- [ ] Reproduction of substantial part? [Yes/No — analysis]
- [ ] Any fair dealing defence applicable? [research/study / criticism/review / parody/satire / news / legal — analysis]

**Trade Mark:**
- [ ] Used as a trade mark? [Yes/No]
- [ ] Substantially identical or deceptively similar? [analysis]
- [ ] Same or similar goods/services? [analysis]
- [ ] Any s122 defence? [own name / descriptive / comparative / prior use / parallel import]

### Defences Available
- [defence] — [likelihood of success]

### Recommendation
🔴 High infringement risk — cease and desist
🟠 Moderate risk — further investigation / legal advice
🟢 Low risk — likely not infringing / defence applies
```

## Reference

- `/Users/max/Code/vibelaw/au/reference/INTELLECTUAL_PROPERTY.md`
- Copyright Act 1968 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/ca1968133/
- Trade Marks Act 1995 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/tma1995121/
- Patents Act 1990 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/pa1990109/
- Designs Act 2003 (Cth): https://www.austlii.edu.au/au/legis/cth/consol_act/da2003111/
- IP Australia: https://www.ipaustralia.gov.au
