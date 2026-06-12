---
name: phishing-social-honeypot-defense
description: "Use for Red Team and Blue Team social-engineering, phishing, canary, deception, and honeypot work: campaign design, lure analysis, awareness tests, telemetry, detection, and response."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, phishing, social-engineering, honeypot, deception, red-team, blue-team]
    related_skills: [sec-dept-orchestrator, sec-osint, malware-triage-ioc-yara]
---

# Phishing, Social Engineering, Honeypots, and Deception

## Overview

Use this for the human-layer and deception wing of Security. This is the false idol chamber: lures, pretexts, canaries, honey assets, decoy services, response workflows, and telemetry.

## Active Red-vs-Blue Skill Refinement

Security improves by active opposition. Red and Blue are not separate static modes; they are paired teams actively battling inside a scoped arena so both sides get sharper.

- Red Team: attack, probe, chain weaknesses, evade, phish/social-engineer, stress RF/network/app/API surfaces, and produce proof-of-attack.
- Blue Team: detect, block, hunt, contain, instrument, harden, write detections/playbooks, and produce proof-of-defense.
- `soop-sec`: sets the arena, assigns Red and Blue lanes, tracks rounds, forces evidence capture, prevents stale assumptions, and turns lessons into skill/profile updates.

Every engagement should define: arena, Red objective, Blue objective, assets/targets, allowed intensity, round timing, evidence artifacts, scoring, and refinement output.

End every engagement with an after-action review:
1. What Red got through.
2. What Blue caught or blocked.
3. What both sides missed.
4. Which detection, hardening, exploit-path, or workflow changed.
5. Which skill/profile/doc needs to be patched before the next round.

## Eval Battle Report Layer

In active Red-vs-Blue engagements, Eval is the referee and professional reporter. Eval may design or review constraints/sandbox and scoring before the round, then write the battle report after the round: winner by objective, evidence, holes, retest plan, and required skill/profile/doc patches.

## Workflow

1. Classify task: lure analysis, Red Team action, mailbox triage, canary token design, honeypot service, deception telemetry, or blue-team response.
2. Define mode, audience/target class, pretext boundaries, telemetry, retention, and debrief/reporting path.
3. For phishing analysis: preserve headers, URLs, attachment hashes, screenshots, and redirect chain.
4. For Red Team actions: specify objective, pretext, delivery channel, success metric, telemetry, and debrief requirements.
5. For honeypots/canaries: instrument access logs, source IP, user-agent, timestamp, token ID, and alert route.
6. Report signal quality, false positives, privacy exposure, response gaps, and recommended next actions.

## Deliverables

- Red-team campaign brief.
- Blue-team phishing analysis report.
- Awareness exercise plan.
- Canary-token placement plan.
- Honeypot architecture/design brief.
- Detection rules and response playbook.

## Pitfalls

- Failing to name Red role, Blue role, arena, scoring, and refinement output.
- Confusing scare metrics with security improvement.
- Building deception telemetry without a response owner.
- Mixing sealed evidence with normal status reporting.

## Verification Checklist

- [ ] Mode, audience, and scope documented.
- [ ] Telemetry and data handling documented.
- [ ] Alerts tested or campaign measurements defined.
- [ ] Debrief/remediation path exists where applicable.
- [ ] Findings separate observed facts from assumptions.
