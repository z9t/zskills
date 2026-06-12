---
name: sec-dept-orchestrator
description: Use when routing security department work across OSINT, supply-chain forensics, reverse engineering, malware triage, mobile analysis, firmware analysis, credential tooling, and evidence reporting. Loads the right Sec skill before digging.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, routing, department, orchestration, forensics]
    related_skills: [oss-forensics, ghidra-malware-re, android-malware-re, ios-frida-re, firmware-uefi-re, malware-triage-ioc-yara, memory-network-malware-forensics, language-specific-malware-re, binary-diffing-re, web-js-wasm-re, frida-dynamic-instrumentation]
---

# Sec Department Orchestrator

## Overview

This is the map room. Use it to classify Sec requests, choose the right specialist skill, preserve evidence, and avoid turning every task into generic security process. The department covers practical investigation: OSINT, GitHub/package forensics, reverse engineering, malware triage, mobile and firmware analysis, memory/network forensics, and safe reporting.

## When to Use

- User asks to "build out sec", investigate suspicious artifacts, reverse engineer a binary, APK, IPA, firmware, or malware sample.
- User asks for breach/blackhat/forum balance in research.
- User asks about GitHub compromise, deleted commits, supply-chain artifacts, IOC extraction, malware behavior, or firmware/UEFI/PLC analysis.
- Do not use for routine app development unless a real security question exists.

## Workflow

1. Classify the artifact/source: repo/package, binary, APK, IPA/Mach-O, firmware, memory dump, PCAP, logs, web bundle, or forum/source research.
2. Load one specialist skill, not the whole museum:
   - GitHub/package compromise: `oss-forensics`.
   - Native malware/Ghidra: `ghidra-malware-re`.
   - Android APK: `android-malware-re`.
   - iOS/Mach-O/Frida: `ios-frida-re` plus `frida-dynamic-instrumentation`.
   - Firmware/UEFI/PLC: `firmware-uefi-re`.
   - YARA/IOC/report triage: `malware-triage-ioc-yara`.
   - Memory dump or PCAP: `memory-network-malware-forensics`.
   - Go/Rust/.NET malware: `language-specific-malware-re`.
   - Binary comparison: `binary-diffing-re`.
   - JS bundle/WASM/API client RE: `web-js-wasm-re`.
   - Web application security / OWASP-style app+API review: `web-application-security`.
   - JS/PHP/API code review: `js-php-api-security`.
   - Red-vs-Blue phishing/social-engineering, canaries, honeypots: `phishing-social-honeypot-defense`.
   - RF/wireless/network operations security: `rf-netops-security`.
3. Create a case directory with immutable `evidence/`, derived `work/`, and final `report/`.
4. Run cheap deterministic triage first: file type, hashes, strings, metadata, archive listing.
5. Escalate to dynamic analysis only after static questions are written.
6. End with a short report: what is known, how it was proven, what remains unknown, and next safe steps.

## Command Palette

```bash
mkdir -p case/{evidence,work,report}
shasum -a 256 evidence/* > case/report/hashes.sha256
file evidence/* > case/report/file-types.txt
strings -a evidence/sample 2>/dev/null | tee case/work/strings.txt | sed -n '1,200p'
```

For GitHub/package incidents, start with `oss-forensics` before binary RE. For external underground/forum research, use `research-source-workflows` and keep direct evidence separate from snippets or secondary reporting.

## Active Red-vs-Blue Skill Refinement

Security improves by active opposition. Red and Blue are not separate static modes; they are paired skill tracks that battle each other so both sides get sharper.

- Red Team skills: attack, probe, chain weaknesses, evade, phish/social-engineer, stress RF/network/app/API surfaces, and produce proof-of-attack.
- Blue Team skills: detect, block, hunt, contain, instrument, harden, write detections/playbooks, and produce proof-of-defense.
- `soop-sec`: sets the arena, assigns Red and Blue lanes, tracks rounds, captures evidence, and coordinates skill/profile updates.
- Eval (`soop-eval` / `qa-eval`): scores the battle, identifies holes, writes the battle report, and owns the after-action improvement record.

Every engagement should define: arena, Red objective, Blue objective, Eval owner, assets/targets, round timing, evidence artifacts, scoring, battle-report format, and refinement output.

### Wording rule

Do not bury Security docs in caveat boilerplate. Use direct "Red Team skills" and "Blue Team skills" framing. Add caveats only when they change the actual task, tool choice, or evidence requirement.

NotebookLM / source-handling pitfall: do not collect the user's live hardware signatures when they asked for known-device signatures from downloaded RE material. Do not redact sources unless explicitly asked, and do not use shouty `FULL UNREDACTED` titles; unredacted is normal. See `references/notebooklm-security-source-handling.md`.

End every engagement with an Eval-led battle report:
1. Red objective and result.
2. Blue objective and result.
3. Winner by objective, with evidence.
4. What Red got through.
5. What Blue caught or blocked.
6. What both sides missed.
7. Holes in arena design, constraints, evidence, or sandbox.
8. Which detection, hardening, exploit-path, or workflow changed.
9. Which skill/profile/doc needs to be patched before the next round.
10. Retest requirements.

## Evaluation Battle Report Layer

Eval is mandatory for serious Red-vs-Blue engagements. Treat `soop-eval` / `qa-eval` as the independent referee, test designer, and battle-report authority.

Eval responsibilities:
- design or review the arena, constraints, sandbox, allowed intensity, scoring rubric, evidence requirements, and stop conditions;
- observe Red and Blue outputs without becoming either side;
- decide who won each objective and why;
- identify holes in Red technique, Blue detection/containment, and the engagement design itself;
- produce the professional battle report / due-process record;
- specify the skill/profile/doc patches and retests required before the next round.

`soop-sec` runs the Security combatants. Eval judges the battle and owns the battle report. Security may provide arguments and evidence; Eval adjudicates.

## Evidence Standard

- Keep original samples, captures, firmware, APKs, IPAs, memory dumps, and logs immutable. Work on copies.
- Record hashes, file sizes, tool versions, timestamps, and exact commands.
- Separate observed facts from hypotheses. Label confidence.
- Choose red-team or blue-team methods according to the assigned engagement, scope, and evidence requirements.
- For forum/underground/source work, label access limits and keep evidence provenance separate from conclusions.
- Produce analyst notes that another agent can reproduce from paths and commands.



## Full Department Buildout Pattern

If the user asks to "build out the Security department," do not stop at skills. A complete department buildout includes profiles, role docs, routing prompts, profile aliases, visual identity, copied/enabled skills, org docs, notebook/source packs, and verification. See `references/security-department-buildout.md` for the full checklist and the 2026-06-12 correction that produced it.

See `references/red-blue-security-department-modes.md` for the later correction: Security profiles and skills must preserve red-team and blue-team as first-class modes. Do not bake "defensive only" or blanket prohibitions into class identity; put arena, Red objective, Blue objective, intensity, evidence requirements, and stop conditions in the task/card.

See `references/red-blue-active-engagement-refinement.md` for the user-corrected doctrine: Security improves through active Red-vs-Blue battles and after-action skill refinement.

Use `templates/red-blue-battle-report.md` when creating the Eval-owned battle report for a serious engagement. The org copy lives at `/Users/max/org/departments/security/templates/red-blue-battle-report-template.md`, but the skill template is the portable source for future agents.

Use `references/security-knowledge-base-prompt-packs.md` when Max asks for per-profile Security knowledge-base/NotebookLM prompt packs covering sci papers, talks, books, forums, Red/Blue docs, SOUL drafts, and skill loadout suggestions.

Use `references/security-kb-red-blue-balance-pass.md` when Security KB/profile research drifts Blue-heavy or Red-light and Max asks for every lane to have both a Red Team side and a Blue Team side. The required shape is not a token paragraph: create or patch `docs/red-blue-balance.md`, `red-team.md`, `blue-team.md`, `area-of-responsibility.md`, and `SOUL.md` for each profile, with paired battle fixtures and Eval scoring hooks.

Use `references/security-kb-batch-dispatch.md` when Max points at a directory of Security knowledge-base research prompts and says they are "all for you" or asks to dispatch agents/Kanban/do them all. Dispatch one lane per profile prompt, batch workers in parallel where practical, then run a deterministic verification pass over required files and source-manifest row counts before reporting. If a worker times out, inspect the output folder first; a timeout may still leave a complete artifact set.

Use `references/hardware-signature-re-notebooklm.md` when Max asks for a NotebookLM based on his hardware signatures or Mac/firmware reverse-engineering profile. It captures the working pattern: probe hardware, redact stable private IDs, curate RE-relevant signatures, map them to Security profiles, add sparse external Apple/RE sources, and verify NotebookLM with a Red Team skills / Blue Team skills query.

## Common Pitfalls

1. Loading a heavy RE workflow before proving what kind of artifact you have.
2. Mixing source snippets, dynamic observations, and decompiler guesses as if they were equally proven.
3. Adding security/governance theater to unrelated work. Stay practical.
4. Running malware or untrusted firmware tools on the host instead of in a lab.
5. Forgetting to hash originals before unpacking or decompiling.
6. Treating "build out the department" as "add a few skills." The department is not complete until profiles, docs, routing, identity, and verification exist.

## Verification Checklist

- [ ] Correct specialist skill was loaded.
- [ ] Evidence directory and hashes exist.
- [ ] Original artifacts were not modified.
- [ ] Commands and tool versions are recorded.
- [ ] Report separates facts, hypotheses, and unknowns.


## Source Notes

Built from this expedition's public-source inventory, especially:
- mukul975/Anthropic-Cybersecurity-Skills: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- Trail of Bits curated Ghidra headless skill: https://github.com/trailofbits/skills-curated
- mitsuhiko Ghidra skill: https://github.com/mitsuhiko/agent-stuff/tree/main/skills/ghidra
- ReVa / reverse-engineering-assistant: https://github.com/cyberkaida/reverse-engineering-assistant
- Cellebrite Ghidra RPC: https://github.com/cellebrite-labs/ghidra-rpc
- P4nda0s reverse skills: https://github.com/P4nda0s/reverse-skills
- Android RE skill: https://github.com/SimoneAvogadro/android-reverse-engineering-skill
- CTF reverse skill corpus: https://github.com/ljagiello/ctf-skills

Use these as quarries, not commandments. Verify commands locally before running them against evidence.

See `references/security-department-buildout.md` for the durable pattern used to turn a large external security skill corpus into a class-level Hermes Sec department stack without mirroring hundreds of narrow skills.

