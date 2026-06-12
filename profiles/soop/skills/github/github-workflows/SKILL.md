---
name: github-workflows
description: "Class-level GitHub operations: auth, repositories, issues, PR lifecycle, review, CI, releases, and gh/curl fallbacks."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [github, git, gh-cli, pull-requests, issues, code-review, ci, releases]
---

# GitHub Workflows

Use this umbrella whenever the user asks to work with GitHub: authenticate, clone/create/fork a repo, manage issues, create or review PRs, monitor CI, merge, configure repository settings, manage releases, or perform GitHub API operations.

## First move: detect repo and auth

```bash
git --version
gh --version 2>/dev/null || true
if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  AUTH=gh
else
  AUTH=curl
fi
REMOTE_URL=$(git remote get-url origin 2>/dev/null || true)
OWNER_REPO=$(printf '%s' "$REMOTE_URL" | sed -E 's|.*github\.com[:/]||; s|\.git$||')
OWNER=${OWNER_REPO%%/*}
REPO=${OWNER_REPO#*/}
```

If `gh` is unavailable or unauthenticated, use `GITHUB_TOKEN` with `curl`. Never ask the user for a secret in chat; ask them to configure it in their shell/profile or use an interactive login.

## Authentication

1. Prefer already-authenticated `gh auth status`.
2. If login is needed on a desktop: `gh auth login`, select GitHub.com and HTTPS.
3. In headless contexts, use a token with `gh auth login --with-token`, but never type or store the token yourself.
4. If `gh` is not installed, use git HTTPS credentials, SSH keys, or `GITHUB_TOKEN` for API calls.
5. Verify with `gh api user` or `git ls-remote`.

## Repository management

- Clone: `gh repo clone owner/repo` or `git clone https://github.com/owner/repo.git`.
- Create: `gh repo create NAME --private|--public --clone`, or POST `/user/repos` with curl.
- Fork: `gh repo fork owner/repo --clone`, or POST `/repos/{owner}/{repo}/forks`.
- Configure: `gh repo edit ...` or PATCH `/repos/{owner}/{repo}`.
- Releases: `gh release create TAG ...` or POST `/repos/{owner}/{repo}/releases`.
- Actions/secrets: prefer `gh` for secrets; REST requires public-key encryption.

## Issues

Use `gh issue list/view/create/edit/comment/close/reopen` when available. With REST, remember `/issues` returns PRs too; ignore records with `pull_request` for issue-only workflows.

Triage loop: list untriaged issues, read details, apply labels/priority, assign owner, and comment with triage notes.

## Pull request lifecycle

1. Start clean: `git fetch origin && git checkout main && git pull origin main`.
2. Create a branch with a conventional prefix (`feat/`, `fix/`, `docs/`, `ci/`, `refactor/`).
3. Make edits with file tools.
4. Validate locally.
5. Stage only scoped paths; in broad parent repos, never `git add .` blindly.
6. Commit with Conventional Commits.
7. Push: `git push -u origin HEAD`.
8. Create PR: `gh pr create ...` or POST `/pulls`.
9. Monitor CI: `gh pr checks --watch`, `gh run view --log-failed`, or REST status/check-run endpoints.
10. Merge only when appropriate: `gh pr merge --squash --delete-branch` or PUT `/pulls/{n}/merge`.

### Broad-root safety

Before committing from a subproject, run:

```bash
git -C /path/to/project rev-parse --show-toplevel
git -C /real/repo/root status --porcelain=v1 -uall -- relative/path/to/project
```

Stage exact project paths, add/update a project `.gitignore` for generated artifacts, and verify staged scope before committing.

## Code review

Use this for local diffs or PR reviews. Always gather big-picture context first:

```bash
git diff main...HEAD --stat
git log main..HEAD --oneline
git diff main...HEAD --name-only
```

Review changed files with both diffs and full-file context. Check correctness, security, code quality, testing, performance, and docs. For PRs, check out locally when possible (`gh pr checkout N` or `git fetch origin pull/N/head:pr-N`).

Output format:

```markdown
## Code Review Summary

### Critical
### Warnings
### Suggestions
### Looks Good
```

Submit GitHub reviews with `gh pr review` or the pull request reviews REST endpoint. Use `APPROVE` only when no blocking issues remain; use `REQUEST_CHANGES` for critical/warning issues; use `COMMENT` for non-blocking observations.

## CI failure loop

1. Identify failing check/run.
2. Fetch logs (`gh run view RUN --log-failed`, or download Actions logs via REST).
3. Reproduce locally if possible.
4. Fix with patch/write tools.
5. Commit and push.
6. Re-check CI. Repeat a bounded number of times, then escalate with concrete blockers.

## Pitfalls

- GitHub password auth is disabled; HTTPS password prompts require a PAT.
- Avoid leaking tokens in command history or chat.
- `gh pr review` line comments need the correct head SHA and diff-side line numbers.
- For curl fallback, set `Authorization: token $GITHUB_TOKEN` and handle pagination for large result sets.
- Do not delete or overwrite user branches without explicit instruction.
