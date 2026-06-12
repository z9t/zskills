---
name: github-workflows
description: "Use when doing GitHub work end-to-end: authentication, cloning/forking/repos, issues, branches, PRs, CI, review, releases, and repository inspection with gh-first and git/curl fallbacks."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [github, gh, git, pull-requests, issues, code-review, repositories, ci]
    related_skills: [requesting-code-review, autonomous-coding-agents]
---

# GitHub Workflows

## Overview

This umbrella covers the GitHub lifecycle. Prefer `gh` when authenticated; fall back to `git` plus GitHub REST/GraphQL via `curl` when needed. Always ground repository state before mutating branches, PRs, issues, releases, or remotes.

## Decision Table

| Intent | Section |
|---|---|
| Login/auth/token/SSH problems | Authentication |
| Clone, fork, create repo, remotes, releases | Repository Management |
| Create/search/triage issues | Issues |
| Branch, commit, push, open/update/merge PR, monitor CI | Pull Request Workflow |
| Review local changes or GitHub PRs | Code Review |
| Count LOC/languages/files | Codebase Inspection |

## Authentication

First check:

```bash
if command -v gh >/dev/null && gh auth status >/dev/null 2>&1; then
  gh auth status
else
  git remote -v
fi
```

Use `gh auth login` for interactive setup. For HTTPS tokens or SSH keys, do not ask the user to paste secrets into chat; have them authenticate in their terminal or configure credentials directly. For scripts, prefer `GH_TOKEN` only if already present in the environment.

## Repository Management

Common tasks:

```bash
gh repo clone OWNER/REPO

gh repo fork OWNER/REPO --clone

gh repo create NAME --private --source=. --remote=origin --push

git remote -v
```

Before changing remotes or publishing a repo, confirm the target owner/name and visibility if ambiguous.

## Issues

Use `gh issue` for normal issue work:

```bash
gh issue list --state open --limit 20
gh issue view <number> --comments
gh issue create --title "..." --body "..." --label bug
gh issue edit <number> --add-label triage --assign @me
```

For issue creation, include reproduction steps, expected behavior, actual behavior, environment, and evidence. Avoid filing duplicates by searching first.

## Pull Request Workflow

Ground state:

```bash
git status --short
git branch --show-current
git diff --stat
git log --oneline -5
```

Typical PR path:

```bash
git checkout -b <branch>
# edit + test
git add <files>
git commit -m "type(scope): summary"
git push -u origin <branch>
gh pr create --fill
```

Monitor CI and review status:

```bash
gh pr checks --watch
gh pr view --json statusCheckRollup,reviewDecision,mergeStateStatus
```

Never merge, close, or force-push unless the user asked for that side effect.

## Code Review

For local changes:

```bash
git diff --check
git diff --stat
git diff
```

For PRs:

```bash
gh pr diff <number>
gh pr view <number> --comments --review
gh pr checkout <number>
```

Review for correctness, security, tests, maintainability, and unintended scope. Inline comments require exact file/line anchors from the current PR diff; verify before posting.

## Codebase Inspection

Use `pygount` or language-specific tools when the user asks about codebase size/composition:

```bash
python -m pip install pygount
pygount --format=summary .
```

Exclude vendored/generated directories when they distort the answer (`node_modules`, `.venv`, `dist`, `build`, generated schemas, etc.).

## Support Files Preserved from Source Skills

The archived source packages retained their original references/templates/scripts. If restoring or expanding this umbrella later, useful source assets include:

- GitHub API cheatsheet
- CI troubleshooting notes
- Conventional commit guidance
- PR body templates for bugfixes/features
- Review output template
- Issue templates for bug reports and feature requests
- `gh-env.sh` helpers

## Common Pitfalls

1. **Assuming `gh` is authenticated.** Always check before using API commands.
2. **Overwriting user work.** Inspect `git status` before checkout/rebase/reset.
3. **Posting comments with stale line numbers.** Re-fetch the PR diff before inline reviews.
4. **Creating duplicate issues.** Search first.
5. **Confusing local verification with CI.** Report both separately.

## Verification Checklist

- [ ] Auth and repo/remote state checked.
- [ ] Side-effect target (repo, issue, PR, branch) confirmed.
- [ ] Local working tree protected.
- [ ] Commands succeeded with real output.
- [ ] CI/review/merge state checked when relevant.
