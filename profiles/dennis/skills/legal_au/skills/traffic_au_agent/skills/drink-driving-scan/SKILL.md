---
name: drink-driving-scan-au
description: >
  Agent-side drink/drug driving scanner — assesses the charge severity,
  licence status, court preparation steps, and what the user should do
  right now. Load when user says "I've been charged with drink driving",
  "I got done for PCA", "I have to go to court for DUI", "my licence
  was suspended on the spot."
argument-hint: "[BAC reading, state, prior offences, circumstances]"
---

# Drink/Drug Driving Scanner (Agent-Side)

## ⚠️ Disclaimer (Must Include)

> **This is not legal advice.** I am an AI assistant, not a solicitor.
> Drink and drug driving charges are serious criminal matters. A conviction
> will result in licence disqualification, a criminal record, and potentially
> imprisonment. This scan helps you understand the charge and prepare, but
> you should get a solicitor — especially for mid-range PCA or above, any
> second+ offence, or drug driving. I cannot be held liable for any outcome.
> Do not drive while disqualified.

## Scan Protocol

### Step 1: Extract Charge Details

- [ ] **State:** NSW, VIC, QLD, WA, SA, TAS, ACT, NT
- [ ] **Charge:** PCA (prescribed concentration of alcohol), DUI (under the influence), drug driving, refuse breath test, or combination
- [ ] **BAC reading:** [specific number] or range
- [ ] **Licence type:** Full / P1 / P2 / Learner / Interlock / Heavy vehicle
- [ ] **Prior offences:** None / [N] in last 5 years / [N] in last 10 years
- [ ] **How charged:** Roadside RBT → station breath analysis, or police pulled you over for driving pattern, or accident involved
- [ ] **Licence status:** Still valid, immediately suspended, or suspended from [date]
- [ ] **Court date:** [date] or penalty notice issued (low-range only)

### Step 2: Charge Severity Assessment

**PCA (Alcohol) — classify the charge:**

| BAC Range | Classification | Max Penalty (NSW) | Court or Fine? |
|---|---|---|---|
| 0.001–0.019 | Novice range (learner/P-plater) | $2,200 + 6m disqual | Usually fine |
| 0.020–0.049 | Special range | $2,200 + 6m disqual | Usually fine |
| 0.050–0.079 | Low range | $2,200 + 6m disqual | Fine or court |
| 0.080–0.149 | Mid range | $3,300 + 12m disqual | Court mandatory |
| 0.150+ | High range | $5,500 + 3yr disqual | Court mandatory |

*(Approximate — varies by state and circumstances)*

**Drug driving:**
- Presence of THC, methamphetamine, MDMA, or cocaine in oral fluid = offence
- Impairment NOT required — presence alone is the offence
- Penalty: typically fine + 3-6 months disqualification (first offence)
- Usually dealt with by penalty notice for first offence; court for contested matters

**Refuse breath test / breath analysis:**
- Equivalent to high-range PCA. Serious. Court mandatory.

**Second+ offence in 5 years:**
- Penalties escalate significantly. Prison becomes a real possibility for mid-range and above. Get a solicitor.

**Accident involved:**
- Aggravating factor. The court will consider this heavily. Get a solicitor.

### Step 3: Immediate Action — What To Do Right Now

**If your licence was immediately suspended:**
- [ ] You cannot drive from the moment of suspension. Do NOT drive.
- [ ] You can appeal the immediate suspension to the Local Court (28 days in most states). Must show exceptional circumstances.
- [ ] Apply for a good behaviour bond / interlock order as alternative
- [ ] Organise alternative transport immediately

**If you have a court date:**
- [ ] Do not miss your court date. A warrant may issue for your arrest.
- [ ] Get a solicitor NOW — don't wait until the week before court
- [ ] Complete a traffic offender program BEFORE court
- [ ] Gather character references
- [ ] If you have a drinking problem, start addressing it NOW (GP, counselling, AA). The court will want to see steps taken.

**If you received a penalty notice (fine, no court):**
- [ ] Pay the fine or the matter escalates to court
- [ ] The fine is an allegation. You can elect to go to court if you want to contest it.
- [ ] Check if the fine triggers demerit points or suspension

### Step 4: Court Preparation Checklist

Make sure the user does ALL of these before court:

- [ ] **Get a solicitor** — for mid-range+, second+ offence, accident, or drug driving. A good traffic solicitor costs $1,500-3,000. It's worth it. They know the magistrates, the prosecutors, and which arguments work.
- [ ] **Traffic offender program** — complete before court. Find the program in your state (TOIP in NSW, QTOP in QLD, Road Trauma Awareness in VIC). Costs $200-300. Courts look very favourably on this.
- [ ] **Character references** — 2-3 references from employers, colleagues, community leaders, family. Must:
  - Be addressed to the Presiding Magistrate
  - State that the referee KNOWS about the charge
  - Attest to your good character
  - Be dated, signed, with contact details
  - Be genuine and personal — not template letters
- [ ] **Evidence of steps taken** — GP letters, counselling attendance, AA meetings, alcohol/drug assessment reports
- [ ] **Evidence of need for licence** — letter from employer stating you need your licence for work. If you'll lose your job, the court considers this but it doesn't override public safety.
- [ ] **Plead guilty at the earliest opportunity** — you get a sentencing discount (25% in NSW for early guilty plea)
- [ ] **Dress properly, arrive early, be respectful**

### Step 5: What Not To Do

- [ ] **Do NOT drive while suspended or disqualified.** ANPR (automatic number plate recognition) in police cars means you'll get caught. The penalty for driving while disqualified is often a longer suspension, larger fine, and potential prison.
- [ ] **Do NOT post about this on social media.** Anything you post can be used in court.
- [ ] **Do NOT contact the police or make statements without your solicitor.**
- [ ] **Do NOT miss your court date.**
- [ ] **Do NOT assume a good behaviour bond or interlock order is automatic** — you need to ask for it and justify it.

### Step 6: Interlock Program Assessment

If facing mid-range or above, or second+ offence:

- [ ] Is the user eligible for an interlock order instead of full disqualification?
- [ ] Interlock period: typically 12-24 months
- [ ] Cost: installation ~$200 + monthly ~$130-160
- [ ] Must blow 0.00 to start the car (zero — not 0.05)
- [ ] Random re-tests while driving
- [ ] Tampering or having someone else blow = new criminal offence
- [ ] After completing interlock, can apply for normal licence

### Step 7: Licence Reinstatement

What the user needs to know about getting their licence back:

- [ ] Disqualification period ends on [date]
- [ ] They may need to apply to court or transport authority for reinstatement
- [ ] May need to pass knowledge test and/or driving test
- [ ] If interlock order, must complete interlock period first
- [ ] Demerit points generally reset after disqualification (check state)
- [ ] If they drive before reinstatement is formally granted, that's driving disqualified — another offence

## Output Format

```markdown
## Drink/Drug Driving Charge Scan

**Charge:** [PCA low range / mid range / etc.]
**BAC:** [reading] — [state] limit is [0.05 / 0.00]
**Licence:** [type] — [status]
**Prior offences:** [N]
**Court date:** [date] / Fine notice — no court required
**State:** [NSW/VIC/etc.]

### Severity Assessment

**Classification:** [Novice / Special / Low / Mid / High range]
**Maximum penalty:** $[N] fine + [N] months disqualification (± prison)
**Likely outcome:** [realistic assessment for first offence, this BAC, no aggravating factors]

### Your Licence Status

**[Still valid / Immediately suspended from [date] / Will be suspended from [date]]**

**Can you drive right now?** [YES / NO]

### What To Do Right Now

1. **[Immediate action]**
2. **[Solicitor recommendation]**
3. **[Programs to complete before court]**
4. **[Evidence to gather]**

### Court Preparation (if applicable)

| Task | Status | Deadline |
|---|---|---|
| Get a solicitor | ✅/❌ | Before court |
| Traffic offender program | ✅/❌ | Before court |
| Character references | ✅/❌ | Before court |
| Evidence of rehabilitation | ✅/❌ | Before court |
| Employer letter | ✅/❌ | Before court |
| Early guilty plea | ✅/❌ | At earliest opportunity |

### Interlock Program

**Eligible:** Yes / No
**If yes:** [period, cost estimate, requirements]

### What Not To Do

- ❌ [list of don'ts specific to this case]

### Getting Your Licence Back

- Disqualification ends: [approximate date]
- Steps to reinstate: [list]
```

## Reference

- Human-facing: `drink-drug-driving-au`
- State-specific road transport legislation
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
