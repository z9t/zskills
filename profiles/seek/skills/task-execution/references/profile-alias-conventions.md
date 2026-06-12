# Profile Alias Setup — Patterns and Conventions

## Short Aliases (Hermes)
Created via `hermes profile alias <profile-name> --name <alias>`.
Writes a shell script to `~/.local/bin/<alias>`.

### Local Machine (Max)
| Profile | Short Alias | Notes |
|---------|-----------|-------|
| seek | seek | Already existed |
| soop | soop | Already existed |
| builder | build | |
| qa-eval | eval | |
| agent-eval | ageevl | |
| scout | sct | |
| dennis | denn | |
| denuto | denu | |
| knall | knll | |
| knowall | kall | |
| browserqa | brows | |
| designer | desi | |
| animator | anim | |
| architect | arche | `arch` conflicts with `/usr/bin/arch` |
| research | srch | |
| mia-ollama | mia | Already existed |
| macsec | msec | |
| minim | min | |
| noelhelp | nohelp | |
| perfeng | pfeng | |
| swiftui | swif | New — macOS development |

### z9t-hub
| Profile | Alias | Notes |
|---------|-------|-------|
| zsoop | zsoop | Default active_profile |
| zscout | zsc | |
| zqa-eval | zqa | |
| ZBuilder | zbuild | |
| noel-knowall | noel | |
| ava-design-z | ava | |
| emma-ui-z | emma | |
| liam-cloud-z | liam | |
| noah-fullts-z | noah | |
| olivia-ops-z | olivia | |
| theo-netops | o | |
| zarchitect | zarch | |

## Compound Aliases (.zshrc)
Three patterns per profile:
- `<alias>mod` = `<alias> model && <alias>` (switch model then launch)
- `<alias>up` = `<alias> update && <alias>` (update then launch)
- `<alias>upmod` = `<alias> update && <alias> model && <alias>` (update, model, launch)

For z9t-hub profiles, the compound aliases SSH first:
- `zsup` = `Z 'hermes update --profile zsoop && hermes --profile zsoop'`
- `zscup` = `Z 'hermes update --profile zscout && hermes --profile zscout'`

## Stale Alias Cleanup
When a profile is renamed or deleted, remove:
1. `~/.local/bin/<old-name>` (the hermes wrapper script)
2. `.zshrc` entries referencing the old name
3. `~/.hermes/active_profile` if it pointed to the deleted profile

## active_profile
File at `~/.hermes/active_profile` — determines which profile `hermes` uses without `-p`.
On z9t-hub: set to `zsoop`.
On this machine: set to `seek` (was missing, causing profile context to bounce).
