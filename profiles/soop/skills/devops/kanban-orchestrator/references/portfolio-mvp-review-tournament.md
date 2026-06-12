# Portfolio MVP review tournament

Use when the user asks multiple specialist profiles to review recently active projects, cross-check each other's reports, score report quality/readiness, and assign MVP leads.

## Trigger phrases

- "review all recently active projects"
- "activity in last 2 weeks"
- "get perfeng, architect, qa-eval, browserqa/browser-qa to report"
- "check each other's reports"
- "rate reports /10 and readiness /10"
- "highest gets pick, lowest gets lowest readiness"

## Orchestrator workflow

1. Discover actual profile names first.
   - The user may say `browser-qa`, but the configured profile may be `browserqa`.
   - Never invent hyphenated aliases; use discovered names.

2. Create a machine-readable scope manifest before fanning out.
   - Search for Git repositories under the user's code root.
   - Treat activity as recent commit, dirty working tree, or recent filesystem modification within the requested window.
   - Include path, latest commit, recent commit sample, dirty count/sample, and mtime.
   - Mark duplicate/reference/workbench copies separately so reviewers can avoid double-counting.

3. Create one shared instruction file.
   - Define output directory and report filenames.
   - Require exact commands, exit codes, stdout/stderr excerpts, files inspected, and caveats.
   - Require `test, do not assume` language.
   - Ban destructive actions: no deletes, resets, broad formatting, live credential use, or secret printing.

4. Fan out primary reports in parallel.
   - `perfeng`: performance, latency, scalability, startup/build/runtime cost, benchmarks or benchmark gaps.
   - `architect`: product boundary, architecture, integration contracts, MVP scope, dependency risk.
   - `qa-eval`: reproducibility, tests, CI/local gates, red/green/env-caveat classification.
   - `browserqa`: browser/UI/manual flows, local web/app smoke tests, visual evidence where applicable.

5. Fan in to cross-review cards.
   - Each specialist cross-reviews the other three reports.
   - Gate every cross-review card on all primary report cards.
   - Require report-quality scores /10, evidence-check notes, adjusted readiness scores /10, readiness ranking, and report-quality leaderboard.

6. Final synthesis card.
   - Gate on all cross-reviews.
   - Aggregate report-quality and project-readiness scores.
   - Apply the user's assignment rule: highest report-quality specialist gets first pick/recommendation of project to lead to MVP; lowest report-quality specialist gets/recommended the lowest-readiness project unless safety/fit makes that clearly inappropriate.
   - Produce both Markdown and JSON final artifacts.

## Graph shape

```text
primary perfeng   ┐
primary architect ├─> cross perfeng   ┐
primary qa-eval   ├─> cross architect ├─> final synthesis / lead assignment
primary browserqa ┘   cross qa-eval   │
                       cross browserqa ┘
```

## Active update / follow-up checks

When a scheduled orchestrator check is asked to update the tournament rather than create it:

1. Inspect the named task ids with `hermes kanban show <id> --json`. If every known id returns `no such task`, do not assume the graph vanished: list boards with `hermes kanban boards list --json`, identify the board that contains the portfolio graph, and rerun every check with `--board <slug>`.
2. Treat the current/active board as untrusted for scheduled checks. A different workstream may have become current since the tournament was created.
3. Verify artifacts separately from task status. A card can be `done` while later events record an iteration-budget failure, or it may write report files before failing/blocking. Report such artifacts as partial/uncertified unless the card is completed cleanly.
4. For blocked cross-review cards, re-probe only the startup/runtime condition that caused the hold; do not dispatch them back into the same crash loop unless the root cause has changed.
5. In the concise user update, include: what changed, current statuses for the graph, running/blocked card(s), artifact presence/missing files, and the next expected gate. End with an explicit judgement: complete, still gated, or blocked.

## Pitfalls

- Do not do the review yourself. The orchestrator may discover scope and write manifest/instructions, but the specialists must perform the reports.
- Do not let cross-review cards start before all primary reports are complete.
- Do not collapse all specialists into a single card; the value comes from independent perspectives and peer scoring.
- Do not treat dirty working tree alone as product activity without asking reviewers to verify. It is a discovery signal, not proof of MVP relevance.
- Do not double-count reference/workbench clones as separate products unless the reviewer finds independent product activity.
- Do not say a provider is simply “exhausted” when evidence differs between fresh non-interactive, direct API, and already-open interactive profile paths. Record it as an invocation-path/credential-state discrepancy until proven.
