# Department Skill Lane Scope Correction

Session learning from department-wide skill research/evaluation lanes.

## Failure mode

A prompt bundle asked workers to research best-in-class evidence, find useful skills, compare exemplar skills, distill stronger skill stacks, and evaluate current skills.

Some synthesis/review output drifted into broad Security ownership, approval gates, redaction gates, and governance layers. The user clarified this was outside lane and made the result worse: more blockers, slower workflows, and watered-down skills rather than sharper skills.

## Correct interpretation

For skill-evolution lanes, the primary objective is capability improvement:

- stronger skills
- sharper workflows
- better evidence grounding
- better exemplar extraction
- practical operator leverage
- concrete patch/create backlog
- A/B fixtures that measure whether skills actually got better

## Eval vs Security distinction

Evaluation is central and unchanged. Eval should own A/B testing, fixture design, scoring, and quality comparison.

Security is also a valid department, but it should not hijack unrelated lanes. Bring Security in only when:

- Security is explicitly in the card/role description;
- the user asks for Security review;
- the task is inherently about credentials, secrets, destructive/live external mutation, or similar hard risk;
- there is a glaring red-flag / everything-is-about-to-fall-down moment.

Do not add Security-flavoured boilerplate, redaction gates, approval gates, or blocker-heavy process to ordinary research/evaluation/skill-improvement work.

## Corrective card pattern

```text
Revise the synthesis using Max's lane-boundary correction.

Hard lane boundary:
- Do not do a security review.
- Do not add Security as a cross-department owner.
- Do not add approval gates, redaction gates, blocker gates, or governance layers.
- Do not create downstream blocker cards.
- Preserve Eval as the A/B testing and quality-measurement mechanism.
- Stay in the requested lane: skill research/evaluation/evolution.

Deliverable:
- capability-first synthesis focused on stronger skills, sharper workflows, evidence, exemplar skills, practical leverage, concrete patch/create backlog, and skill-quality eval fixtures.
```

## Practical rule

If adding a sentence would slow the lane down but not make the skill better, cut it. If adding Eval makes skill quality measurable, keep it. If adding Security merely feels prudent but was not requested and is not a hard risk, do not add it.
