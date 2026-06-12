---
name: js-php-api-security
description: "Use for Red Team and Blue Team JavaScript, PHP, and API security review: Express/Next/Vite/browser clients, PHP/Laravel/WordPress-style code, REST/GraphQL/webhooks, auth/session review, exploit paths, and fixes."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, javascript, php, api, appsec, code-review, red-team, blue-team]
    related_skills: [web-application-security, web-js-wasm-re, oss-forensics]
---

# JavaScript, PHP, and API Security

## Overview

Use this when the webapp ruins are specifically JS/PHP/API. It covers Node/Express/Next/Vite/browser clients, PHP/Laravel/WordPress-style code, REST/GraphQL/webhooks, session/auth, serialization, uploads, integration glue, exploitability, and fixes.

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

1. Inventory stack: framework, package manager, PHP version, Node version, routes, middleware, auth/session, DB, storage, uploads, webhooks.
2. Trace trust boundaries:
   - request input -> validation -> authorization -> business logic -> storage/output
   - client auth token -> API gateway -> backend role checks
   - webhook signature -> queue/job -> side effects
3. Review high-risk JS/PHP/API sinks:
   - SQL/NoSQL/ORM raw query construction
   - command/file/path/template injection
   - unsafe `eval`, `innerHTML`, unserialize/deserialization
   - missing authz on object IDs/admin routes
   - weak JWT/session/cookie/CORS/CSRF config
   - upload MIME/path handling
   - SSRF via fetch/curl/file_get_contents
   - GraphQL introspection/resolver auth and rate limits
4. Produce mode-appropriate findings: file, line/function, exploitability preconditions, minimal proof, remediation, test idea, detection idea.

## Pitfalls

- Assuming frontend checks enforce backend authorization.
- Missing webhook signature verification and replay windows.
- Overlooking PHP stream wrappers and path traversal.
- Ignoring CORS/CSRF/session cookie interactions.
- Reporting a bug without a proof path or regression test idea.

## Verification Checklist

- [ ] Mode, routes, and trust boundaries mapped.
- [ ] Findings include code location and proof/control evidence.
- [ ] Sensitive evidence handled according to the card.
- [ ] Fix includes validation/authz/session guidance.
- [ ] Regression test or detection idea included.
