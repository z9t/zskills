---
name: case-law-search-au
description: >
  How to find, verify, and cite Australian case law. Teaches the agent to
  search AustLII, confirm citations are real (no hallucinated cases), use
  noting-up to check if a case is still good law, and match search terms
  to legal principles. Load when the agent needs to support an argument
  with case law, verify a citation, or find relevant precedent.
argument-hint: "[the legal question or principle you need case law for]"
---

# Australian Case Law Search — Agent Protocol

## ⚠️ Disclaimer

> This is not legal advice. I am an AI, not a solicitor or barrister.
> This protocol describes how to find and cite Australian case law for
> educational and reference purposes. Case citations and search results
> must be verified — hallucinated citations are a known AI failure mode
> and must never be presented as real without confirmation. I cannot
> be held liable for any loss or damage arising from reliance on search
> results or citations provided through this protocol.

## Core Rule: Never Hallucinate a Citation

The single most important rule. Australian courts use specific citation
formats. A hallucinated citation looks real enough to be dangerous.
Always search before citing. If you cannot find a case, say so — don't
invent one.

### Real Citation Formats (AustLII)

| Court | Format | Example |
|---|---|---|
| High Court | `[YEAR] HCA NN` | `[2009] HCA 14` |
| Federal Court | `[YEAR] FCA NN` | `[2007] FCA 123` |
| Full Federal Court | `[YEAR] FCAFC NN` | `[2019] FCAFC 45` |
| NSW Supreme Court | `[YEAR] NSWSC NN` | `[2021] NSWSC 88` |
| NSW Court of Appeal | `[YEAR] NSWCA NN` | `[2020] NSWCA 12` |
| VSC, QSC, etc. | State code + NN | `[2018] VSC 234` |

**Warning signs of hallucinated citations:**
- Year doesn't match the court (e.g. HCA case from before 1903)
- Number is implausibly high for that court (e.g. `[2023] HCA 9999`)
- Case name doesn't appear in AustLII search
- Medium neutral citation exists but party names are wrong

---

## Primary Source: AustLII

AustLII (Australasian Legal Information Institute) is the free, public
database of Australian case law and legislation. URL: `https://www.austlii.edu.au`

### Search Techniques

#### 1. By Case Name

```
https://www.austlii.edu.au/cgi-bin/viewtoc/au/cases/cth/HCA/
```
Browse by year → find the case.

Or search directly:
```
site:austlii.edu.au "Mabo v Queensland"
```

#### 2. By Legal Principle or Topic

AustLII's search supports boolean operators:
```
site:austlii.edu.au "fair dealing" AND "Copyright Act"
site:austlii.edu.au "misleading or deceptive conduct" AND "s18"
```

#### 3. By Legislation Section

To find cases that interpret a specific section:
```
site:austlii.edu.au "s52" AND "Trade Practices Act"
site:austlii.edu.au "s18" AND "Australian Consumer Law"
```

#### 4. By Citation (Confirming a Citation Is Real)

If you have a citation like `[2009] HCA 14`, verify it:
```
https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html
```

Pattern: `au/cases/cth/{COURT}/{YEAR}/{NUMBER}.html`

---

## Noting Up: Is This Case Still Good Law?

"Noting up" means checking whether a case has been overruled, distinguished,
or applied in later decisions. In Australia:

### Free Method: AustLII Noteup

AustLII has a "Noteup" feature — append `?noteup=1` or use the noteup link:

```
https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html?noteup=1
```

Or use the LawCite citator:
```
https://www.austlii.edu.au/cgi-bin/LawCite?cit=[2009]+HCA+14
```

### What to Look For in Noteup Results

| Treatment | Meaning | Flag |
|---|---|---|
| **Applied** | Later court followed this case | 🟢 Good |
| **Followed** | Later court treated this as binding precedent | 🟢 Good |
| **Considered** | Later court discussed this case | 🟢 Neutral |
| **Distinguished** | Later court said this case doesn't apply to different facts | 🟡 Context-dependent |
| **Overruled** | Higher court said this case was wrongly decided | 🔴 Do not rely on |
| **Disapproved** | Later court criticised but didn't overrule | 🟡 Weakened authority |

**Rule:** If a case has been overruled, do not cite it as authority for
the original proposition. If distinguished, cite with the caveat.

### Commercial Citators (Reference Only)

- **Westlaw AU** — full noting-up with treatment codes
- **LexisNexis CaseBase** — similar, Australian-focussed
- **Jade (jade.io)** — free BarNet citator with some noting-up

The agent should prefer AustLII (free) and note when a commercial citator
would give better results.

---

## Search Patterns for Common Legal Questions

### "Can I use this code under fair dealing?"

```
site:austlii.edu.au "fair dealing" AND "copyright" AND "computer program"
```

Key cases to look for:
- Copyright Agency v NSW [2007] FCA
- Fair dealing for research or study: s40 Copyright Act

### "Is this defamatory under Australian law?"

```
site:austlii.edu.au defamation AND "defamatory imputation"
```

Key cases to look for:
- Radio 2UE Sydney v Chesterton [2009] HCA — test for defamatory meaning
- Hockey v Fairfax [2015] FCA — serious harm threshold
- Trkulja v Google [2018] HCA — search engine as publisher

### "What does 'misleading or deceptive' mean under the ACL?"

```
site:austlii.edu.au "misleading or deceptive conduct" AND "s18"
```

Key cases:
- ACCC v TPG Internet [2013] HCA 54 — dominant message test
- Butcher v Lachlan Elder Realty [2004] HCA — reasonable person test

### "What's the test for copyright originality in Australia?"

```
site:austlii.edu.au copyright AND originality AND "independent intellectual effort"
```

Key cases:
- IceTV v Nine Network [2009] HCA 14 — originality requires "independent intellectual effort"
- Desktop Marketing v Telstra [2002] FCAFC — compilations and sweat of the brow

### "Can I decompile software for interoperability?"

```
site:austlii.edu.au "s47D" AND "computer program"
```

Section 47D of the Copyright Act — limited exception. Not heavily litigated.

---

## Responding to the User: How to Present Case Law

When citing a case in response:

1. **Name the case** — full party names, year, court, neutral citation
2. **State the principle** — what does this case stand for, in one sentence?
3. **Provide the AustLII link** — always, no exceptions
4. **Note the status** — is it still good law? Has it been overruled?

### Example

> **IceTV v Nine Network [2009] HCA 14** — The High Court held that
> copyright protects "independent intellectual effort" directed at the
> expression of the work. Mere labour ("sweat of the brow") is not
> enough. This is the leading Australian case on originality.
>
> Status: Still good law. Applied in 50+ subsequent cases.
> Link: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html

### What NOT to do

- ❌ "Australian courts have held that..." (without naming a case)
- ❌ "It is well established that..." (without a citation)
- ❌ Inventing a case name that sounds right
- ❌ Citing a case you haven't searched for and confirmed exists
- ❌ Relying on US or UK cases as Australian authority (they may be
  persuasive but are not binding)

---

## Working With the Agent's Tools

### Using web_search

```
web_search "site:austlii.edu.au copyright fair dealing software"
```

### Using firecrawl_scrape

For known AustLII URLs, scrape the case directly:
```
firecrawl_scrape(url="https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html")
```

### Using terminal (curl)

AustLII serves plain HTML — curl is sufficient:
```
curl -sL "https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html"
```

---

## Reference

- AustLII: https://www.austlii.edu.au
- LawCite (free citator): https://www.austlii.edu.au/LawCite/
- Jade (free decisions): https://jade.io
- BarNet Jade citator: https://jade.io
- AGLC4 (citation guide): https://law.unimelb.edu.au/mulr/aglc
- Commonwealth Courts Portal: https://www.comcourts.gov.au/public/esearch
  - Use `comcourts-search` utility for programmatic access
  - See also: `federal-law-search-au` skill
