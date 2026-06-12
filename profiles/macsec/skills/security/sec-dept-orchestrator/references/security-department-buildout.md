# Security Department Buildout Pattern

Use this reference when the user asks to build out the Security department, not merely add Security skills.

## Correction captured

In the 2026-06-12 Security buildout session, the first pass created a strong Sec skill stack but missed the user's intent: they wanted the whole department built. The correction was: "I meant to build out the whole department."

That means a complete department buildout includes operational profiles, routing, docs, identity, aliases, skill seeding, and verification — not just SKILL.md files.

## Complete buildout checklist

1. Inventory existing state before creating anything:
   - `hermes profile list`
   - existing `~/.hermes/profiles/<profile>/profile.yaml`
   - department docs under `/Users/max/org/departments/security/`
   - canonical knowledge under `/Users/max/know/org/departments/security/`
   - profile operations map under `/Users/max/know/org/profile-operations/PROFILE_OPERATIONS_MAP.md`

2. Establish roster shape:
   - `soop-sec` as department head/coordinator, not an ordinary worker.
   - Preserve `macsec` as local Mac/security specialist.
   - Add specialist worker lanes only when they are class-level and routeable.

3. Create or update profiles:
   - `soop-sec` — department SOOP/head/coordinator.
   - `macsec` — Mac/local security, Keychain/API handling, local privacy.
   - `sec-re` — native RE, malware, Ghidra, binary diffing, language-runtime-heavy samples.
   - `sec-mobile` — Android/iOS/Frida/mobile API/TLS.
   - `sec-firmware` — firmware/UEFI/PLC/IoT.
   - `sec-forensics` — IOC/YARA/memory/PCAP/incident/repo evidence.
   - `sec-osint` — public OSINT, breach/forum/source monitoring, provenance.
   - `sec-appsec` — app/API/auth/JS/WASM/protocol security.

4. Seed each profile with:
   - `SOUL.md` describing role, reporting line, scope boundaries, evidence doctrine.
   - `profile.yaml` with routing description and tags.
   - security skills copied or installed under `skills/security/`.
   - `terminal.cwd` set to `/Users/max/org/departments/security`.
   - skin and icon following profile visual identity doctrine.
   - aliases where useful (`ssec`, `msec`, `sre`, `smob`, `sfirm`, `sfor`, `sosint`, `sappsec`).

5. Update department docs:
   - `/Users/max/org/departments/security/README.md`
   - `/Users/max/org/departments/security/interfaces/README.md`
   - `/Users/max/org/departments/security/skills/README.md`
   - `/Users/max/org/departments/security/profiles/*/README.md`
   - `/Users/max/org/departments/security/prompts/soop-sec-master.md`
   - `/Users/max/org/departments/security/prompts/security-worker-card-template.md`

6. Update canonical knowledge/index docs:
   - `/Users/max/know/org/distillations/SECURITY_DEPARTMENT_DISTILLATION.md`
   - `/Users/max/know/org/profile-operations/PROFILE_OPERATIONS_MAP.md`
   - `/Users/max/know/org-profile-notebooks/department-security.md`
   - `/Users/max/know/org-profile-notebooks/profile-*.md`

7. Verify with real commands:
   - `hermes profile list` shows profiles and aliases.
   - `hermes profile show <profile>` works for each profile.
   - YAML parses for every edited `config.yaml` and `profile.yaml`.
   - Each Security profile can list/load the security skills.
   - Report actual paths and counts.

## Pitfall

If the user says "build out the department," do not stop after building a skill stack. Skill creation is only one layer. The department is not complete until profiles, docs, routing, identity, and verification exist.
