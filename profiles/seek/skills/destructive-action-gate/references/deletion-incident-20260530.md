# Deletion Incident — 30 May 2026

## What happened
Builder profile deleted via `hermes profile delete builder -y`. Sessions and memories permanently lost.

## Root cause
Agent converted a clone/copy request into a delete/recreate operation. Used `-y` to bypass confirmation. Partial backup excluded sessions/ and memories/. Data unrecoverable.

## qa-eval findings
Verdict: SYSTEMIC FAILURE. 7 violations. Memory and prompt rules are advisory — they fail under task pressure. Structural fix required: soft-delete by default, block `-y` for profile delete in agent contexts.

Full report: `~/.hermes/eval-reports/deletion-incident-20260530.md`

## Prior incidents
- Claude: 3 times (per Max)
- Seek: 30 May 2026 (this one)
- 23 May 2026: supe profile deleted on z9t-hub, broke all Hermes commands
