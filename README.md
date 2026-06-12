# zskills Hermes profile distributions

Publication-candidate Hermes profile distributions for the z9t profile fleet.

This repository contains sanitized profile source directories under `profiles/` and matching `.tar.gz` archives under `archives/`.

Important: this is a multi-profile repository. Current Hermes `profile install` expects a single distribution with `distribution.yaml` at the source root, so install a specific subdirectory after cloning rather than running `hermes profile install github.com/z9t/zskills` directly.

## Published profiles

- agent-eval
- animator
- architect
- browserqa
- builder
- default
- dennis
- denuto
- designer
- knall
- knowall
- macsec
- minim
- perfeng
- qa-eval
- research
- scout
- seek
- soop

## Skipped profiles

- mia-ollama
- noelhelp / noel-hand

## Safety notes

The source profiles were repacked from the parent verified export bundle and then re-sanitized before publication. The repack excludes runtime state, credential files, hidden skill archives, curator backups/state, usage/audit logs, locks, caches, links, and known private/secret-bearing skills detected during content review.

Validation evidence:

- `CHECKSUMS.sha256`
- `manifests/published_profiles.json`
- `validation/sanitization_report.json`

See `INSTALL.md` for installation commands.
