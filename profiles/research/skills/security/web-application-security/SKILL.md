---
name: web-application-security
description: "Use for web application security in Red Team or Blue Team mode: OWASP-style app/API testing, auth/session/access-control review, SSRF/XSS/SQLi/file upload risk, security headers, exploit-path discovery, hardening, and evidence-backed remediation."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, webapp, appsec, api, owasp, red-team, blue-team]
    related_skills: [sec-dept-orchestrator, web-js-wasm-re, oss-forensics]
---

# Web Application Security

## Overview

Use this for web application security in either Red Team or Blue Team mode. The trail runs through routes, auth boundaries, sessions, APIs, templates, client bundles, server code, storage, deployment headers, exploitability, detection, and remediation. Bring back proof, not smoke.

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

1. Define engagement arena and assigned lane: host/app/repo, environment, allowed tests, intensity, data-handling rules.
2. Inventory surface: routes, APIs, auth/session flows, roles, file upload/download, webhooks, admin panels, third-party integrations, deployment headers.
3. Review high-risk classes first:
   - broken access control / IDOR
   - auth/session/cookie/JWT/OAuth mistakes
   - injection: SQL/NoSQL/command/template
   - XSS/CSP/template escaping
   - SSRF / open redirect / path traversal
   - upload, deserialization, dependency, CORS, CSRF
4. For each finding, collect proof appropriate to the assigned engagement: path, request shape, code location, expected vs observed behavior, impact, detection opportunity, and remediation.
5. Keep sensitive evidence redacted in reports unless the card asks for a sealed evidence artifact.

## Report Shape

- Mode and scope assumptions.
- Executive risk summary.
- Findings with severity, evidence, impact, remediation, verification.
- Red-team path or blue-team control map.
- Non-findings / checked surfaces.
- Unknowns and recommended next tests.

## Pitfalls

- Mistaking scanner output for proof.
- Reporting theoretical bugs with no reachable path.
- Forgetting whether the task is red-team proof-of-impact or blue-team hardening.
- Logging tokens, cookies, PII, or secrets in normal reports.

## Verification Checklist

- [ ] Mode and scope documented.
- [ ] Findings reproduce or controls verify.
- [ ] Evidence includes code/request path.
- [ ] Sensitive evidence handled according to the card.
- [ ] Remediation or next red-team step is specific and testable.
