# Distilled Knowledge File Templates

Templates for the four knowledge files created during a remote agent audit.
These go in the audited user's `~/.hermes/` directory.

## 1. PROJECT-<name>.md

```markdown
# <Project Name> — <One-line description>

## Overview
<2-3 sentences. Who, what, where, why. Include origin story if known.>

## Core Infrastructure
| Component | Location | Details |
|-----------|----------|---------|
| ... | ... | ... |

## Key Technical Details
### <Subsystem>
- Fact 1
- Fact 2

### Pain Points
- What the user has complained about
- What's broken or frustrating

## Session Context
- <N> sessions mention <topic>, <N> <topic>, <N> <topic>
- <Project> is the dominant/background theme

## Timeline
- Date: Event
- Date: Decision/change
```

## 2. INFRASTRUCTURE.md

```markdown
# <Name>'s Infrastructure — Network, Services & Access

## Network (<subnet>, gateway <ip>)
| IP | Hostname | Device | Access |
|----|----------|--------|--------|
| ... | ... | ... | ... |

## <Machine> Services
- Service: <port> (credentials reference)

## Hermes Install
- Source/brew/pip location
- <N> profiles: <name> (active, model), <name>, ...
- <N> skill categories, <N> sessions

## Key Credentials (from .env)
- KEY_NAME, KEY_NAME (never values)

## External Tools
- Claude: <N> sessions, project: <name>
- Other: ...

## Automation
- Cron: <job> (schedule)
```

## 3. HERMES-CONFIG-AUDIT.md

```markdown
# Hermes Config Audit — Issues & Recommendations

## Current State
- Model, provider, gateway settings
- Profiles, sessions, skills

## Issues Found
### Critical
1. **<Issue>** — <what and why it matters>

### Important
2. **<Issue>** — <impact>

### Minor
3. <Issue>

## Recommendations
1. <Action> (priority: high/medium, effort: minutes/hours)
2. <Action>

## Working Well
- <Thing that's already good>
```

## 4. NOTEBOOKLM-RECOMMENDATIONS.md

```markdown
# NotebookLM Setup — Recommended lmbooks

nlm CLI: <path> (v<version>)
Auth: <status>

## Recommended lmbooks
### 1. <Name> (PRIORITY)
<What it covers>
Sources: <list of .md files, exports, PDFs>
Artifacts: <audio/report/quiz suggestions>

### 2. <Name>
...

## Post-Auth Workflow
1. nlm login
2. nlm notebook create "<Name>"
3. nlm source add <nb-id> --file <path>
4. ...

## Notes
- Keep at 60-70% capacity
- Sessions expire ~20 min
```
