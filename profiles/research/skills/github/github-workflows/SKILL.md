---
name: github-workflows
description: Use when working with GitHub repositories, authentication, issues, pull requests, code review, releases, or repository inspection. Consolidates gh/git/curl workflows into one class-level playbook.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [github, git, gh, pull-requests, issues, code-review]
    related_skills: []
---

# GitHub Workflows

## Overview

Use this umbrella for GitHub work from Hermes: authentication, repository setup, branch/PR lifecycle, issue triage, code review, CI inspection, releases, and codebase inventory. Start with read-only discovery, then use `git`/`gh`/GitHub REST deliberately.

## When to Use

- User asks to clone, fork, create, inspect, or manage a GitHub repository.
- User asks to create/triage/update issues.
- User asks to review a PR or local diff.
- User asks to open/update/merge a PR.
- User asks about GitHub auth, remotes, SSH keys, tokens, releases, tags, or CI.
- User asks for LOC/language composition or repo claim verification.

## Discovery First

```bash
git status --short --branch
git remote -v
gh auth status 2>/dev/null || true
gh repo view --json nameWithOwner,defaultBranchRef,url 2>/dev/null || true
```

Never assume the current directory is the repo the user means. If no repo is present, clone/fetch only after identifying the URL or owner/name.

## Authentication

Use the least powerful path that works:

1. Existing `gh` session: `gh auth status`.
2. Git HTTPS token from credential manager / environment.
3. SSH key auth.
4. Headless `gh auth login --with-token` only when the user has provided/approved the token path. Do not ask the user to paste secrets into chat.

Verify:

```bash
gh api user --jq .login
git ls-remote <remote-url> HEAD
```

## Repository Management

Common commands:

```bash
gh repo clone OWNER/REPO
cd REPO
git fetch --all --prune
gh repo create OWNER/NEW --private --source=. --remote=origin --push
gh release list
gh release create vX.Y.Z artifact.zip --notes-file RELEASE_NOTES.md
```

For destructive operations (delete repo, force push, release deletion), stop and obtain explicit confirmation.

## Issues

```bash
gh issue list --state open --limit 30
gh issue view <n> --comments
gh issue create --title "..." --body-file issue.md --label bug
```

Triage pattern: reproduce/read evidence, classify severity, link affected files/PRs, propose next action. Avoid turning vague reports into precise claims without verification.

## Pull Request Lifecycle

```bash
git checkout -b feature/name
git add . && git commit -m "..."
git push -u origin HEAD
gh pr create --fill --base main --head feature/name
gh pr checks --watch
gh pr view --web
```

Before opening or updating a PR: run tests/lints relevant to the change and include real output in the report.

## Code Review

Review local diffs or PRs with fresh context:

```bash
git diff --stat
git diff --check
gh pr diff <n>
gh pr view <n> --json files,comments,reviews,checks
```

Output findings by severity with file/line evidence. Do not nitpick style unless it affects correctness, maintainability, performance, or security.

## Codebase Inspection

Use `pygount` or language-specific tools for repository inventory:

```bash
python -m pip install pygount
pygount --format=summary --folders-to-skip .git,node_modules,dist,build .
```

For claim verification, compare README/marketing claims against implementation files and tests; cite paths and commands.

## Common Pitfalls

1. **Skipping `git status`.** Dirty worktrees and detached HEADs cause accidental commits.
2. **Using `gh` without verifying auth.** Always check auth and repo target first.
3. **Inventing CI status.** Read `gh pr checks` or workflow runs.
4. **Merging without explicit instruction.** Merge, force-push, and delete actions require confirmation.
5. **Reviewing only the patch.** Inspect surrounding code and tests when findings depend on context.

## Verification Checklist

- [ ] Repository, branch, remote, and auth were verified.
- [ ] Any write action used the intended owner/repo.
- [ ] Tests/checks were run or blockers reported honestly.
- [ ] PR/issue URLs or IDs were returned for external side effects.
- [ ] Destructive actions were explicitly approved.
