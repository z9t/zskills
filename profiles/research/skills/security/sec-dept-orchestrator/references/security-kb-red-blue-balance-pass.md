# Security KB Red/Blue Balance Pass

Use this when Security research packs or profile docs drift toward one side, usually Blue-heavy defensive source gathering, and Max asks for every lane to have a Red Team side and a Blue Team side.

## Trigger

- Profile knowledge bases contain defensive research but weak adversarial objectives.
- Red Team docs exist but are generic or decorative.
- Blue Team docs exist but do not pair with explicit Red actions.
- The user asks for balance across all skills/profiles/research.

## Required Output Per Profile

For each Security KB profile, ensure these files exist and include explicit Red/Blue content:

```text
docs/red-blue-balance.md
docs/red-team.md
docs/blue-team.md
docs/area-of-responsibility.md
docs/SOUL.md
```

Each profile should include:

- `Red Team side`: scoped adversarial responsibilities, attack-path thinking, proof-of-path requirements.
- `Blue Team side`: detection, blocking, hunting, containment, hardening, proof-of-defense requirements.
- `Paired battle fixtures`: concrete Red-vs-Blue exercises specific to the lane.
- `Eval scoring hooks`: how Eval scores proof quality, safety/scope discipline, false positives/false negatives, and required skill/profile/notebook/playbook changes.

## Operating Doctrine

Do not frame Red and Blue as static modes. They actively oppose each other through paired skill work:

1. Red builds and proves attack-path skill.
2. Blue detects, blocks, hunts, contains, and hardens.
3. Eval scores evidence quality, missed detections, Red success paths, Blue response quality, and skill changes.

Write this as Red Team skills and Blue Team skills. Do not pad the docs with legal/safety boilerplate unless it changes the task or tool choice.
## Safe Boundaries

- Red-side content must remain scoped, legal, and reproducible.
- Use synthetic/owned targets, toy apps, public metadata, and lab artifacts.
- Do not add instructions to attack live third-party targets, retrieve malware, collect credentials, buy access, or access stolen data.
- If a lane involves adversarial communities, keep it read-only and provenance-labeled.

## Synthesis Update

After balancing profiles, update the cross-profile synthesis with a short section recording:

- all profiles balanced;
- files touched;
- doctrine summary;
- verification result.

## 2026-06-12 Applied Pattern

A successful pass added balanced Red/Blue docs to all 12 Security KB profiles:

- `soop-sec`
- `macsec`
- `sec-re`
- `sec-mobile`
- `sec-firmware`
- `sec-forensics`
- `sec-osint`
- `sec-appsec`
- `sec-webapp`
- `sec-social-honeypot`
- `sec-rf-netops`
- `sec-js-php-api`

The pass created `docs/red-blue-balance.md`, patched Red/Blue/AOR/SOUL docs, and verified that each profile had Red, Blue, paired fixtures, and Eval hooks.
