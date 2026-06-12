# Redkey Agency — Claude Code Optimization Case Study

**When:** 2026-05-20
**Source:** Exported Claude Code data from a Melbourne web agency managing ~22 Perth clients.
**Operator:** Jack, username `redkey`, machine `Rs-MacBook-Pro`, Tailscale `tailb2aa70.ts.net`.

## Raw Numbers

| Metric | Value |
|---|---|
| Analysis period | 25 Apr – 20 May 2026 (24 days) |
| Total commands in history | 3,488 |
| Unique sessions | 240 |
| Avg commands/session | 14.5 |
| Unique projects | 22 |
| Total messages in PM sessions | 97,847 |
| Total tool calls (PM only) | 15,263 |
| Unique tools | 69 |

## Tool Distribution (red-key_pm)

| Tool | Count | % |
|---|---|---|
| Bash | 6,643 | 43.5% |
| Read | 3,293 | 21.6% |
| Edit | 2,020 | 13.2% |
| TaskUpdate | 510 | 3.3% |
| TaskCreate | 425 | 2.8% |
| ToolSearch | 355 | 2.3% |
| Write | 259 | 1.7% |
| MCP (Playwright) | ~600 | 3.9% |
| MCP (Chrome DevTools) | ~300 | 2.0% |
| MCP (Google Workspace) | ~200 | 1.3% |
| Agent | 146 | 1.0% |

Key insight: Bash + Read + Edit + Write = 80% of all tool calls. The MCP plugins
handle browser interaction and email.

## Client Projects (by command volume)

| Commands | Client | Type |
|---|---|---|
| 1,528 | red-key_pm | Internal cockpit/PM dashboard |
| 678 | binsmart | Skip bin hire |
| 275 | HypnosisSolutionsPerth | Health services |
| 209 | superiorconcretewalls | Construction |
| 139 | hairshop | Hair salon e-commerce |
| 116 | poweramp | Electrical |
| 115 | Campaquip | Camping equipment (Shopify) |
| 105 | Bayside-Solicitors | Law firm |
| 68 | Undercover-Concepts | Automotive |
| 63 | adkey | Advertising |
| +11 more | Evergreen, ProtektAuto, ALLBARS-2, etc. | Various |

## Mechanical Waste Identified

| Pattern | Occurrences | Tokens wasted | Scripted? |
|---|---|---|---|
| "commit push everything" | 107 | ~75K | → `git-ship` |
| `/clear` + `/compact` | 93 | ~140K | → `redkey-context` (CLAUDE.md) |
| One-word confirms ("y", "ok") | 154 | ~30K | → permission allowlist |
| Image pastes | 358 in PM | ~700K+ | → `a-eyes` integration |
| `/webdev:spinup` + `/webdev:implement` | 38 | ~200K | → `redkey-spinup` |
| Manual SEO report requests | 30 | ~150K | → `redkey-report` |
| Playwright screenshots | 400+ MCP calls | ~300K | → `redkey-snap` |
| **Total** | | **~1.6M tokens** | **~865K saved/month** |

## Tool Mix by Project Type

| Tool | PM (internal) | Client (binsmart) | E-commerce (hairshop) | Law firm (Bayside) |
|---|---|---|---|---|
| Bash | 43% | 26% | 68% | 56% |
| Read | 22% | 21% | 14% | 17% |
| Edit | 13% | 27% | 3% | 6% |
| MCP browser | 9% | 13% | 9% | — |
| MCP Google | — | — | — | 12% |
| Task mgmt | 6% | 6% | — | — |

E-commerce projects are Bash-heavy (build tooling). Law firm uses Google Workspace
MCP heavily (email management). PM project has the most tool diversity.

## Custom Slash Commands Discovered

From `red-key_pm/claude_system/plugins/`:

| Plugin | Commands |
|---|---|
| webdev | spinup, implement, design, add, learn |
| code | implement, design, refine |
| seo | report, interpret |
| sys | cmdsync, refresh, error_report |
| sc | analyze, troubleshoot |
| flow | guided |

## SSH Access Pattern

Both machines on same Tailscale network (`tailb2aa70.ts.net`). The pattern for
granting access without asking the operator for credentials:

1. Generate the setup script with our public key embedded
2. Operator runs it → enables Remote Login, adds key to authorized_keys
3. We connect via Tailscale MagicDNS: `ssh redkey@rs-macbook-pro.tailb2aa70.ts.net`

No credential sharing needed — just a bash script the operator reviews and runs.

## Skills That Compound the Savings

- **a-eyes** (`~/Documents/Code/a-eyes/`): Structured visual feedback instead of image pastes
- **pidge** (`~/Documents/Code/pidge/`): Cross-project agent messaging, replaces manual copy-paste between Claude sessions

Combined: `a-eyes observe URL → pidge send to cockpit-session → Claude reviews structured evidence`
instead of `take screenshot → paste into Claude → describe what you see → make changes`.

## What Stayed with Claude (judgment required)

- UI design ("spaceship console" requests)
- SEO interpretation and strategy
- Client email content drafting
- Bug root-cause analysis
- Theme selection between variants (though a-eyes compare provides the evidence)
