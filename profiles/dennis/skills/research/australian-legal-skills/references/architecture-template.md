# Two-Tier Australian Legal Skills — Directory Template

Every practice area follows this structure. Create both tiers; don't ship one without the other.

```
~/Code/skillmd/library/legal_au/
├── AUSTRALIAN_LEGAL_REFERENCE.md    # canonical reference — legislation, regulators, terminology
├── README.md                         # library index
│
├── <area>_au/                        # HUMAN-FACING TIER — educational reference
│   └── skills/
│       └── <skill-name>/
│           └── SKILL.md              # explains the law, context, options, cases
│
├── <area>_au_agent/                  # AGENT-FACING TIER — operational scanners
│   └── skills/
│       └── <skill-name>/
│           └── SKILL.md              # scanning protocol, checklist, risk flags, output format
│
└── legal/                            # FULL US LIBRARY (151 skills, 11 practice areas)
    └── <plugin>/
        └── skills/
            └── <skill-name>/
                └── SKILL.md          # original US skill — template for adaptation
```

## Active Practice Areas

| Area | Human Tier | Agent Tier | Status |
|---|---|---|---|
| commercial | `commercial_au/skills/nda-review/SKILL.md` | — | Human done, agent pending |
| privacy | `privacy_au/skills/privacy-review/SKILL.md` | — | Human done, agent pending |
| product | `product_au/skills/launch-review/SKILL.md` | — | Human done, agent pending |
| publishing | 4 skills in `publishing_au/skills/` | 3 skills in `publishing_au_agent/skills/` | Both done |
| traffic | 4 skills in `traffic_au/skills/` | 4 skills in `traffic_au_agent/skills/` | Both done |
| corporate | — | — | Planned |
| employment | — | — | Planned |
| ip | — | — | Planned |
| regulatory | — | — | Planned |

## Naming Convention

- Human tier: `*_au/` suffix, skill names use hyphens (`nda-review`, `copyright-publishing`)
- Agent tier: `*_au_agent/` suffix, skill names use hyphens (`copyright-scan`, `defamation-scan`)
- Mirror mapping: `copyright-publishing` (human) ↔ `copyright-scan` (agent)
