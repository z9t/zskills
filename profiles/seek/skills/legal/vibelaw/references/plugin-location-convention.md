# Plugin Location Convention

Where plugins live and why.

## Rule

- **Legal plugins** (idiot-check, localiser) → live in `~/Code/vibelaw/plugins/`
  and in `~/.hermes/plugins/`. Shipped with the VibeLaw legal package.
- **General/infrastructure plugins** (job-split-n-soop) → live in
  `~/Code/skillmd/plugins/` as canonical home. Shipped via SkillMD sync.
  NOT in vibelaw — vibelaw is self-contained for legal, not a general plugin
  warehouse.

## Rationale

Vibelaw is a legal skills package. It should be self-contained for anything
a legal user needs. General agent orchestration (job-split, Kanban tools,
etc.) belongs in SkillMD where it's available to all profiles, not just
legal ones.

## Deployment

- **SkillMD plugins:** `bash ~/Code/skillmd/plugins/sync.sh` → copies to
  `~/.hermes/plugins/<name>/`
- **Vibelaw plugins:** `install.sh` copies them during setup.
  Dockerfile COPYs them at build time.
- **After deploying:** `hermes gateway restart` to pick up new plugins.

## Dennis Profile

Dennis config enables three plugins:
```yaml
plugins:
  enabled:
    - idiot-check       # legal (from vibelaw)
    - localiser          # legal (from vibelaw, installs localiser separately)
    - job-split-n-soop   # infrastructure (from skillmd)
```

job-split-n-soop is NOT bundled in the Dennis profile distribution — it's
infrastructure that users install separately via skillmd sync.
