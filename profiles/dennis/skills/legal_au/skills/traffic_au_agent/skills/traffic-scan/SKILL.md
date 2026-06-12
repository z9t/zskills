---
name: traffic-scan-au
description: >
  Agent-side traffic offence scanner — run against a fine or infringement
  notice to identify issues, challenge strategies, and next steps. Checks
  fine validity, identifies procedural errors, and recommends whether to
  pay, review, or contest. Load when user says "I got a speeding fine",
  "check this ticket", "can I get out of this", "should I go to court."
argument-hint: "[details of the fine — what, where, when, how much, camera or police]"
---

# Traffic Fine Scanner (Agent-Side)

## ⚠️ Disclaimer (Must Include)

> **This is not legal advice.** I am an AI assistant, not a solicitor. This
> scan identifies potential issues with a traffic infringement notice but is
> not a substitute for professional legal advice. Traffic law varies by state
> and is fact-specific. If the fine is large, you're facing licence suspension,
> or you intend to go to court, get advice from a traffic solicitor.
> I cannot be held liable for any outcome.

## Scan Protocol

### Step 1: Extract Fine Details

Pull from the infringement notice (or user's description):

- [ ] **Issuing authority** — which state/body (Revenue NSW, Fines Victoria, QRO, police, council)
- [ ] **Offence type** — speeding, red light, mobile phone, seatbelt, registration, other
- [ ] **Offence details** — alleged speed / limit, location, date, time
- [ ] **Fine amount** — total payable (and early payment discount if applicable)
- [ ] **Demerit points** — how many points this offence carries
- [ ] **Camera or police-issued** — camera fine (photo) or pulled over by officer
- [ ] **Due date** — when payment or response is required
- [ ] **Your current demerit point total** — crucial for suspension risk

### Step 2: Fine Validity Check

**Camera fines — check the photo:**
- [ ] Can you identify the driver? (If not you, nomination deadline applies)
- [ ] Is the number plate correct and clearly visible?
- [ ] For red light: does the photo show the vehicle BEFORE the line turned red? (If you entered on yellow, you have a defence — you must stop if safe, but if the light turned red after you entered, it's not a red light offence)
- [ ] For speed: is the alleged speed close to what you recall?

**Police-issued fines:**
- [ ] Did the officer identify themselves and explain the offence?
- [ ] Were you shown the speed reading on the device?
- [ ] Was the speed detection device properly used?

**Procedural issues to check:**
- [ ] Is your name, address, and licence number correct on the notice?
- [ ] Is the date of offence correct?
- [ ] Is the location specific enough? "M1 Motorway" vs "M1 Motorway, 200m north of Wahroonga exit"
- [ ] Is the fine within the statutory time limit (usually 12 months from offence)?
- [ ] Have you already paid this fine or received a caution for it?

### Step 3: Defence Check

For each potential defence, assess viability:

**🔍 Signage check (speeding):**
- [ ] Was the speed sign clearly visible? (Photograph it if unclear)
- [ ] Was it the correct size and placement per Australian standards? (AS 1742)
- [ ] Was the speed zone change properly signposted?
- [ ] Was there anything obstructing the sign? (Vegetation, truck, building work)

**🔍 Camera calibration:**
- [ ] Cameras must be calibrated and certified. Calibration certificates exist.
- [ ] You can request the calibration certificate (sometimes works, sometimes they provide it)
- [ ] If the camera wasn't calibrated to standard, you have a defence — but this is rare and technical. Needs a solicitor.

**🔍 Medical emergency:**
- [ ] Were you responding to a genuine medical emergency?
- [ ] Evidence needed: hospital admission records, doctor's letter, witness statements
- [ ] "I was running late" doesn't count. "My passenger was having a heart attack" does.

**🔍 Not the driver:**
- [ ] Were you NOT driving at the time?
- [ ] Nominate the actual driver via statutory declaration
- [ ] ⚠️ False nomination is a serious criminal offence — do NOT nominate someone who wasn't driving

**🔍 Duress or necessity:**
- [ ] Were you forced to speed by threat of violence? (Duress)
- [ ] Was speeding necessary to prevent a greater harm? (Necessity — very narrow)

### Step 4: Demerit Point Risk

- [ ] How many points does the user currently have?
- [ ] How many points will this offence add?
- [ ] Will this push them to or over the suspension threshold?
- [ ] Are there other pending fines that might add points?
- [ ] When do existing points expire? (3 years from offence date in most states)

**If approaching suspension:**
- [ ] Good behaviour bond / period available? (12 months, must not exceed 2-point limit)
- [ ] Professional driver? (some states have higher limits or different schemes)
- [ ] Need licence for work? (relevant for hardship application)
- [ ] Double demerit period? (NSW/ACT public holidays — check dates)

### Step 5: Strategy Recommendation

Based on all the above:

**🟢 PAY IT — cheapest, simplest, move on**
- Fine is small, no viable defence, points are manageable
- Pay by due date for early payment discount if available
- The fine finalises the matter — no further action

**🟡 REQUEST REVIEW — worth a try, costs nothing**
- Minor offence, clean record, requesting caution
- Signage was arguably unclear (photograph it)
- Exceptional circumstances you can document
- Write a polite letter, attach evidence. 50/50 chance, but no downside.

**🟠 CONTEST — has a genuine issue, consider court**
- Procedural error in the fine (wrong date, wrong location, wrong person)
- Strong signage or calibration defence
- You're willing to accept court costs if you lose (~$80-200 on top of fine)
- The stakes justify it (licence at risk, large fine)

**🔴 GET A SOLICITOR — serious, don't DIY**
- Large fine, demerit points will trigger suspension, or you're going to court
- The technical defence (camera calibration, signage) needs expert evidence
- You have prior offences and the magistrate may impose a heavier penalty

## Output Format

```markdown
## Traffic Fine Scan

**Fine:** [offence type] — [amount]
**Issued by:** [authority]
**State:** [NSW/VIC/QLD/etc.]
**Points at risk:** [N] (current total: [N], threshold: [N])

### Validity Check

| Check | Status |
|---|---|
| Details correct | ✅ / ⚠️ [issue] |
| Photo clear | ✅ / ⚠️ [issue] |
| Procedural issues | ✅ None / ⚠️ [list] |

### Defence Assessment

[For each potential defence, rate viability]

| Defence | Viability | Evidence Available | Effort Required |
|---|---|---|---|
| Signage | ❌ None | No signage issues | — |
| Medical emergency | ❌ None | No emergency | — |
| Not the driver | ✅ If applicable | Stat dec nominating actual driver | Low |
| Camera calibration | ❌ Low | No evidence of fault | High (needs solicitor) |

### Demerit Point Risk

- Current points: [N]
- After this fine: [N]
- Suspension threshold: [N]
- Risk: 🟢 Safe / 🟡 Approaching / 🔴 Will trigger suspension
- Good behaviour bond available? Yes / No

### Recommendation

**[PAY / REVIEW / CONTEST / SOLICITOR]**

**Why:** [reasoning — one sentence]

**If paying:**
- Amount: $[N] (early payment discount: $[N] if paid by [date])
- Pay via: [state payment portal]

**If reviewing:**
- Write to: [authority] at [address]
- Grounds: [specific grounds]
- Attach: [evidence list]
- Deadline: [date]

**If contesting:**
- Elect court by: [date]
- Court: [Local/Magistrates Court]
- Risk: fine + ~$[N] costs if you lose
- Consider: getting a solicitor

**If getting solicitor:**
- Find a traffic solicitor in [state]
- Legal Aid eligibility check: [link]
- What to bring: fine notice, licence, any evidence, your driving record
```

## Reference

- Human-facing: `traffic-offences-au`
- State revenue/fines bodies (see human skill for links)
- `/Users/max/Code/vibelaw/reference/AUSTRALIAN_LEGAL_REFERENCE.md`
