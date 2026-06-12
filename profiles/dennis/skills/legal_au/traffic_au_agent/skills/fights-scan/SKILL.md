---
name: fights-scan-au
description: >
  Agent-side assault/fight scanner — assesses the charge, self-defence
  viability, evidence needed, and what to do right now. Load when user
  says "I've been charged with assault", "I was in a fight", "I was
  defending myself", "the police want to interview me."
argument-hint: "[what happened, who started it, injuries, police involvement]"
---

# Fights & Assault Scanner (Agent-Side)

## ⚠️ Disclaimer (Must Include)

> **This is not legal advice.** I am an AI assistant, not a solicitor or
> barrister. Assault charges are criminal matters with serious consequences
> including a criminal record and imprisonment. This scan helps you
> understand the charge and prepare, but you MUST get a solicitor before
> speaking to police or going to court. Self-defence is a complex legal
> defence that requires proper legal representation.
> I cannot be held liable for any outcome.

## Scan Protocol

### Step 1: Extract Details

- [ ] **What happened** — brief factual account. Who did what, in what order, where, when
- [ ] **Who started it** — who initiated the physical contact
- [ ] **What was said** — threats, insults, provocation before physical contact
- [ ] **What physical contact occurred** — push, punch, grab, kick, weapon, etc.
- [ ] **Injuries** — to you, to the other person. Describe and photograph
- [ ] **Police involvement** — have police attended, taken statements, arrested anyone
- [ ] **Charge (if known)** — common assault, ABH, GBH, affray, assault police
- [ ] **State** — NSW, VIC, QLD, etc.
- [ ] **Witnesses** — who else was there, contact details
- [ ] **CCTV** — is there likely to be camera footage (pub, street, train station, shop)

### Step 2: Charge Classification

Identify the likely charge based on what happened:

**Common assault** — push, shove, threat without injury. Max 2 years. Typically fine or bond for first offence.

**Assault occasioning actual bodily harm (ABH)** — injury beyond transient: bruising, scratches, black eye, cut lip. Max 5 years (NSW). Community order to suspended sentence. Prison possible for serious or repeat.

**Grievous bodily harm (GBH)** — serious injury: broken bones, permanent disfigurement, loss of consciousness, surgery required. Reckless: max 10-14 years. Intentional: max 25 years. Prison likely.

**Affray** — fighting in public that terrifies bystanders. Even if both consented to fight. Max 10 years.

**Assault police** — assaulting an officer in execution of duty. Prison likely. This is taken extremely seriously.

**Stalking / intimidation** — repeated unwanted contact causing fear. Max 5 years.

### Step 3: Self-Defence Assessment

Self-defence is a complete defence. If established, not guilty. The test
(Zecevic v DPP [1987] HCA 26):

**Limb 1: Did you genuinely believe your conduct was necessary?** (subjective)

- [ ] What did you believe at the time? (Not what was actually happening — what did YOU think was happening?)
- [ ] Did you think you were about to be attacked?
- [ ] Did you think someone else was about to be attacked?
- [ ] Is your belief plausible in the circumstances?
- [ ] Were you intoxicated? (May affect whether belief was genuinely held)

**Limb 2: Was your response proportionate to the threat you perceived?** (objective)

- [ ] What was the threat? (Push vs multiple punches vs weapon)
- [ ] What was your response? (Push back vs single punch vs repeated blows vs weapon)
- [ ] Would a reasonable person in your position consider your response proportionate?
- [ ] Did you continue after the threat was over? (Retaliation ≠ self-defence)
- [ ] Did you have an opportunity to retreat safely? (Not a duty, but a factor)

**Pre-emptive strike:** "He was about to hit me so I hit him first" CAN be self-defence if you genuinely believed an attack was imminent. Harder to establish than responding to an ongoing attack.

**Defence of another:** Protecting your partner, friend, child, or a stranger. Same test applies.

**What self-defence does NOT cover:**
- Retaliation or revenge after the threat is over
- Continuing a fight you could have walked away from
- Excessive force (stabbing someone who shoved you)
- Starting the fight then claiming self-defence when the other person fights back

### Step 4: Evidence Assessment

**Evidence that helps self-defence:**
- [ ] Your injuries — photograph everything (bruises, cuts, swelling, ripped clothing)
- [ ] Medical records — go to a doctor or hospital, get injuries documented
- [ ] Witness statements — anyone who saw what happened and can say the other person started it
- [ ] CCTV footage — request ASAP (CCTV is often overwritten after 7-30 days)
- [ ] Text messages / social media — threats before the incident, or admissions after
- [ ] The other person's history of violence (if known to you and relevant)
- [ ] 000 call recording — if anyone called police, the recording may capture what happened

**Evidence that hurts your case:**
- [ ] You threw the first punch and no imminent threat existed
- [ ] Your injuries are minor but the other person's are serious (disproportionate force)
- [ ] You continued after the threat was over
- [ ] Witnesses say you started it
- [ ] CCTV shows you as the aggressor
- [ ] Social media posts bragging or joking about the fight
- [ ] Prior convictions for violence

### Step 5: What To Do Right Now

**If police want to interview you:**
- [ ] **Do NOT participate in a police interview without a solicitor.** You have the right to silence. Exercise it. Say: "I do not wish to be interviewed without my solicitor present."
- [ ] Anything you say CAN and WILL be used against you in court
- [ ] Police may seem friendly. They are not your friends. They are gathering evidence.
- [ ] Even if you think you did nothing wrong, get a solicitor first

**If you've been charged:**
- [ ] Get a solicitor NOW. Criminal solicitor, not a generalist.
- [ ] Write down everything you remember NOW — timeline, who said what, who was there. Your memory will fade.
- [ ] Photograph your injuries NOW. Bruises develop over 24-48 hours — photograph them as they develop.
- [ ] Get medical attention if injured — this creates a contemporaneous medical record
- [ ] Do NOT post about it on social media. Delete nothing — deleting can look like obstruction.
- [ ] Do NOT contact the alleged victim. This can be witness intimidation or breach of bail.

**If you haven't been charged but police are investigating:**
- [ ] Get a solicitor now. Don't wait to be charged.
- [ ] Preserve evidence (CCTV request, witness contacts, your account written down)
- [ ] Do not speak to police without your solicitor
- [ ] Do not contact the other person

### Step 6: Potential Outcomes

| Outcome | What It Means | When |
|---|---|---|
| Not guilty | Acquitted. No conviction. | Self-defence established or prosecution can't prove charge |
| Section 10 / dismissal | Guilty but no conviction recorded. Clean record. | Minor first offence, good character, extenuating circumstances |
| Conditional Release Order | Conviction + bond to be of good behaviour | Minor assault, first offence |
| Community Correction Order | Conviction + community service or supervision | ABH, more serious common assault |
| Intensive Correction Order | Prison sentence served in community with conditions | Serious ABH, some GBH (NSW) |
| Full-time imprisonment | Gaol | Serious GBH, repeat offences, weapon used |

**Visa implications (non-citizens):**
- A sentence of 12+ months (even if served in the community via ICO) can trigger visa cancellation on character grounds
- Get migration advice as well as criminal advice

## Output Format

```markdown
## Fight / Assault Charge Scan

**Incident:** [brief description]
**Likely charge:** [common assault / ABH / GBH / affray / other]
**State:** [NSW/VIC/etc.]
**Your role:** [aggressor / defender / mutual combat / unclear]
**Police involvement:** [not yet / investigating / charged / court date set]

### Charge Severity

- **Likely charge:** [classification]
- **Maximum penalty:** [N] years imprisonment and/or $[N] fine
- **Typical outcome (first offence, this level):** [realistic assessment]

### Self-Defence Assessment

| Limb | Assessment | Evidence |
|---|---|---|
| Genuine belief (subjective) | ✅ Likely / ⚠️ Arguable / ❌ Unlikely | [reasoning] |
| Proportionate response (objective) | ✅ Likely / ⚠️ Arguable / ❌ Unlikely | [reasoning] |

**Overall self-defence viability:** 🟢 Strong / 🟡 Arguable / 🔴 Weak

### Evidence To Gather

**Urgent (do NOW):**
- [ ] Photograph your injuries
- [ ] See a doctor — medical record
- [ ] Request CCTV from [venue/station/council] — overwritten after [N] days
- [ ] Write down your account — timeline, who did what

**Important (this week):**
- [ ] Contact witnesses — [names if known]
- [ ] Get a solicitor
- [ ] Preserve text messages / social media relevant to the incident

### What To Do Now

1. **[If police contact:]** Do not be interviewed without a solicitor. Say: "I do not wish to be interviewed without my solicitor present."
2. **[If charged:]** Get a criminal solicitor. Legal Aid if eligible.
3. **[If not charged:]** Get a solicitor anyway. Don't wait.
4. **[Evidence:]** [list specific evidence to gather]

### Potential Outcomes

| Scenario | Likely Outcome |
|---|---|
| Self-defence established | Not guilty — acquitted |
| Plead guilty, first offence, minor | Section 10 / CRO / fine |
| Plead guilty, ABH, prior record | CCO / ICO |
| Plead guilty, GBH, weapon | Prison likely |

### If Non-Citizen

⚠️ **Visa alert:** A sentence of 12+ months (including ICO) may trigger visa cancellation. Get migration advice before pleading guilty to anything carrying a 12+ month maximum.
```

## Reference

- Human-facing: `fights-assault-au`
- Zecevic v DPP [1987] HCA 26 (self-defence): https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/1987/26.html
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
