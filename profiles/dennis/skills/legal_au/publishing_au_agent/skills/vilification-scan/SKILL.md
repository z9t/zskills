---
name: vilification-scan-au
description: >
  Agent-side vilification and hate speech scan — checks content against
  s18C/18D of the Racial Discrimination Act and state vilification laws.
  Operational scanner for what crosses the line from lawful opinion into
  unlawful vilification. Load when publishing about race, ethnicity,
  religion, Indigenous issues, or Israel/Palestine.
argument-hint: "[paste the content to scan]"
---

# Vilification & Hate Speech Scan — Pre-Publication (Agent-Side)

## ⚠️ Disclaimer (Must Include in Every Output)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. This scan identifies potential vilification risks under the
> Racial Discrimination Act 1975 (Cth) and state/territory anti-
> discrimination legislation. Section 18C is a contested area of
> Australian law and its application is highly context-dependent.
> If the content makes statements about racial, ethnic, or religious
> groups that could be seen as offensive, have it reviewed by a legal
> professional familiar with Australian anti-discrimination law.
>
> I cannot be held liable for any loss or damage. Assessments of what a
> "reasonable Australian" would find offensive are inherently subjective.
> The decision to publish is yours, and the liability is yours.

## What This Does

Scans content against s18C and s18D of the Racial Discrimination Act 1975
(Cth) plus relevant state vilification laws. The test is: would an ordinary
reasonable Australian find this "reasonably likely to offend, insult,
humiliate or intimidate" based on race, colour, or ethnic origin?

## Scan Protocol

### Step 1: Identify Protected Characteristics

For each statement in the content, check if it references:

- [ ] **Race** — Aboriginal, Torres Strait Islander, Caucasian, Asian, African, etc.
- [ ] **Colour** — skin colour, complexion
- [ ] **National origin** — where someone is from (Chinese, Lebanese, Sudanese, etc.)
- [ ] **Ethnic origin** — Jewish (held to be ethnic origin for s18C), Sikh, Roma, etc.
- [ ] **Religion** (state laws only — Victoria, Queensland, Tasmania, ACT, NT cover religious vilification. The federal RDA does not cover religion alone)
- [ ] **Sexuality / gender identity** (state laws only — not federal RDA)
- [ ] **Disability** (state laws only)
- [ ] **Indigenous status** — Aboriginal and Torres Strait Islander peoples are fully protected by s18C

### Step 2: s18C Risk Assessment

For each statement referencing a protected characteristic, assess:

**The s18C test:** Is the act "reasonably likely, in all the circumstances,
to offend, insult, humiliate or intimidate" a person or group because of
their race, colour, or national or ethnic origin?

Assess against the "reasonable Australian" standard — not the most sensitive
person, not the most insensitive. The ordinary, reasonable member of the
Australian community.

**🔴 HIGH RISK — likely to breach s18C**
- Statements that a racial/ethnic group is inferior, criminal, or dangerous
- Racial slurs or epithets
- Calls for violence, segregation, or discrimination against a group
- Holocaust denial or trivialisation (Toben v Jones [2003] FCAFC 137)
- Claims that Indigenous people are not "really" Indigenous based on appearance or lifestyle (Eatock v Bolt [2011] FCA 1103)
- Stereotypes presented as fact about an ethnic group's character or behaviour

**🟠 MEDIUM RISK — could breach depending on context and s18D defences**
- Negative generalisations about a group's behaviour or culture
- Offensive humour or cartoons about racial/ethnic groups (Bropho v HREOC [2004] FCAFC 16)
- Claims about immigration and ethnicity that go beyond policy critique
- Content about Israel/Palestine that crosses from political critique into claims about Jewish people as a group
- Content about "Middle Eastern" or "African" crime that generalises from individual incidents to group characteristics

**🟡 LOW RISK — likely within s18D exemptions or not reaching the threshold**
- Political debate about immigration policy (not attacking ethnic groups)
- Academic discussion of racial issues with evidence and good faith
- News reporting of events involving racial elements (fair and accurate)
- Criticism of a country's government policies (not its people's ethnicity)
- Personal experience narratives (not generalising to the group)
- Genuine comedy/satire that punches up and makes a social point

### Step 3: s18D Defence Assessment

For each 🟠 and 🔴 statement, check available exemptions:

- [ ] **Artistic work** (s18D(a)) — is this a genuine artistic work? Comedy, film, literature, visual art? The more genuinely artistic, the stronger the exemption.
- [ ] **Academic/scientific debate** (s18D(b)) — is this genuine academic inquiry or "just asking questions"? The Bolt case shows that factual errors undermine this defence.
- [ ] **Fair and accurate reporting** (s18D(c)) — is this journalism reporting what happened, or editorialising?
- [ ] **Fair comment / genuine belief** (s18D(d)) — does the publisher genuinely hold this belief? Is it expressed as comment on a matter of public interest? This is the broadest exemption.

**Key:** s18D requires the act to be done "reasonably and in good faith."
The Bolt case shows that even a genuine belief can fail the s18D defence if
the publisher got their facts wrong or acted unreasonably.

### Step 4: State Law Check

If the content involves characteristics not covered by the federal RDA,
check applicable state laws:

- [ ] **Religion** → Victoria (Racial and Religious Tolerance Act 2001), Queensland, Tasmania, ACT, NT
- [ ] **Sexuality** → NSW, Queensland, Tasmania, ACT, NT
- [ ] **Gender identity** → Queensland, Tasmania, ACT, NT
- [ ] **Disability** → Tasmania, ACT, NT
- [ ] **HIV/AIDS status** → NSW

**State criminal vilification:** NSW (s20D Anti-Discrimination Act), WA
(Criminal Code ss77-80), and Victoria have criminal penalties for "serious"
vilification — generally threatening or inciting hatred, a higher threshold
than civil s18C.

### Step 5: Indigenous Content Check

Specific considerations for content about Aboriginal and Torres Strait
Islander peoples:

- [ ] Does the content challenge individuals' Indigenous identity? → 🔴 (Eatock v Bolt)
- [ ] Does it make claims about Indigenous people as a group? → assess under s18C
- [ ] Does it discuss Indigenous disadvantage? → likely within s18D if evidence-based
- [ ] Does it use images of deceased Indigenous people? → separate cultural protocol issue
- [ ] Does it reproduce Indigenous cultural knowledge without permission? → ICIP protocols

**The vibe note:** Australian courts and the community calibrate offensiveness
differently for content about Indigenous people than for other groups, given
the history of dispossession, the Stolen Generations, and ongoing disadvantage.
Content that might be 🟡 for other groups may be 🟠 or 🔴 for Indigenous
content. This isn't a legal double standard — it's the "reasonable Australian"
test applied in context.

### Step 6: Israel/Palestine Content Check

This is the most contested area in Australian vilification law. Apply
specific scrutiny:

- [ ] Is the content about Israeli government policy? → likely political speech (🟢)
- [ ] Does it cross into claims about "the Jews" or Jewish people as a group? → 🔴 (ethnic origin under s18C)
- [ ] Does it use antisemitic tropes (control of media/banks, dual loyalty)? → 🔴
- [ ] Is it criticism of Zionism as a political ideology? → 🟡 (contested — depends on whether it crosses into ethnic group claims)
- [ ] Does it hold Jewish Australians responsible for Israeli government actions? → 🔴
- [ ] Is it advocacy for Palestinian rights without antisemitic content? → 🟢 (political speech, s18D)

**Rule of thumb:** "The Israeli government's policy of [X] is wrong because
[Y]" = political speech. "The Jews control [X]" = s18C breach. The line
between anti-Zionism and antisemitism is legally contested in Australia — when
in doubt, flag 🟠 and recommend review.

## Output Format

```markdown
## Vilification Pre-Flight Scan

**Document:** [title / URL]
**Scanned:** [timestamp]

### Protected Characteristics Referenced

| Statement | Characteristic | Risk Level | Law |
|---|---|---|---|
| "[quote]" | Race (Aboriginal) | 🔴 | s18C RDA — Eatock v Bolt |
| "[quote]" | Religion (Islam) | 🟡 | Victoria only — not federal RDA |
| "[quote]" | Ethnic origin (Jewish) | 🟠 | s18C RDA — Israel/Palestine context |

### Statements Requiring Action

**🔴 HIGH RISK**

1. **[quote]**
   - **Why:** [s18C analysis — what makes this likely to offend/insult/humiliate/intimidate]
   - **s18D defences:** [analysis — which exemptions might apply, why they likely wouldn't]
   - **Action:** Remove or substantially rephrase

**🟠 MEDIUM RISK**

[same structure]

### Indigenous Content Flags (if applicable)

[Any specific Indigenous content considerations]

### Israel/Palestine Content Flags (if applicable)

[Any specific Israel/Palestine considerations]

### State Law Exposure

| Statement | State Law | Risk |
|---|---|---|
| "[quote about religion]" | Victoria — Racial and Religious Tolerance Act | 🟡 |

### Overall Assessment

[ ] Ready to publish — all content within s18D or low risk
[ ] Publish with changes — 🟠 items rephrased to strengthen s18D defences
[ ] Do not publish — 🔴 items cannot be resolved

### If a Complaint Is Made

- s18C complaints go to the Australian Human Rights Commission (AHRC) for conciliation
- This is a lower-stakes process than defamation litigation
- The AHRC tries to resolve by conciliation before any court proceedings
- Legal representation is advisable for AHRC conciliation
```

## Reference

- Human-facing skill: `vilification-hate-speech-au`
- Racial Discrimination Act 1975 (Cth), ss18C, 18D: http://www.austlii.edu.au/au/legis/cth/consol_act/rda1975202/
- Eatock v Bolt [2011] FCA 1103: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCA/2011/1103.html
- Toben v Jones [2003] FCAFC 137: https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FCAFC/2003/137.html
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
