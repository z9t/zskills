---
name: github
description: "GitHub operations umbrella: authentication, repositories, issues, pull requests, CI, code review, and releases via gh, git, and REST."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [GitHub, Git, Pull-Requests, Issues, Code-Review, CI, Releases]
---

# GitHub Operations

Use this umbrella whenever the user asks to work with GitHub repositories, authentication, issues, pull requests, CI, code review, releases, or GitHub Actions. Prefer `gh` when authenticated; fall back to `git` plus GitHub REST/GraphQL with `GITHUB_TOKEN` when `gh` is unavailable.

## 0. First checks

```bash
git --version
gh --version 2>/dev/null || true
gh auth status 2>/dev/null || true
git remote -v 2>/dev/null || true
```

Inside a repo, derive `OWNER/REPO` once:

```bash
REMOTE_URL=$(git remote get-url origin)
OWNER_REPO=$(echo "$REMOTE_URL" | sed -E 's|.*github\.com[:/]||; s|\.git$||')
OWNER=$(echo "$OWNER_REPO" | cut -d/ -f1)
REPO=$(echo "$OWNER_REPO" | cut -d/ -f2)
```

## Authentication and credentials

- If `gh auth status` is good, use `gh` for API/PR/issue/release work.
- If `gh` is missing or unauthenticated, use `GITHUB_TOKEN` with `curl`.
- Never ask for or type secrets into chat. If the user must create a PAT, direct them to GitHub settings and have them configure it locally.
- Required PAT scopes commonly include `repo`, `workflow`, and `read:org` for organization repos.
- For workflow-file push failures (`refusing to allow an OAuth App to create or update workflow`), refresh the `gh` scope with `gh auth refresh -h github.com -s workflow` before retrying.

## Repository management

Use for clone/create/fork/configure/releases/secrets/actions:

```bash
gh repo clone owner/repo
gh repo create name --private --clone
gh repo fork owner/repo --clone
gh repo view owner/repo
gh repo edit --description "..." --enable-issues=true
gh release create v1.0.0 --title "project v1.0.0" --notes-file /tmp/release-notes.md
```

Fallbacks: plain `git clone`, `git remote`, and REST endpoints `/user/repos`, `/orgs/{org}/repos`, `/repos/{owner}/{repo}`, `/repos/{owner}/{repo}/releases`, and GitHub Actions endpoints.

## Issues and triage

Use for issue creation, search, labels, assignment, comments, close/reopen, and bulk triage.

```bash
gh issue list --state open
gh issue view 42
gh issue create --title "..." --body-file /tmp/issue.md --label bug
gh issue edit 42 --add-label priority:high --add-assignee @me
gh issue comment 42 --body "..."
gh issue close 42 --reason completed
```

Bug report template: description, steps to reproduce, expected behavior, actual behavior, environment. Feature template: description, motivation, proposed solution, alternatives.

## Pull requests and CI lifecycle

Use for branch creation, commits, PR creation, CI monitoring, auto-fixing failures, and merge.

```bash
git fetch origin
git checkout main && git pull origin main
git checkout -b feat/short-description
git add <files>
git commit -m "feat: short description"
git push -u origin HEAD
gh pr create --title "feat: short description" --body-file /tmp/pr-body.md
gh pr checks --watch
gh run view <RUN_ID> --log-failed
gh pr merge --squash --delete-branch
```

If CI fails: inspect failed logs, fix with file tools, commit/push, and re-check until green or blocked.

## Code review

For local changes or PR URLs:

1. Get scope: `git diff main...HEAD --stat`, changed files, commit log.
2. Read the full diff plus file context; diffs alone miss bugs.
3. Check correctness, security, code quality, tests, performance, and documentation.
4. Run relevant tests/linters when feasible.
5. Return or post findings grouped as Critical, Warnings, Suggestions, Looks Good.

For PRs, check out locally (`gh pr checkout N` or `git fetch origin pull/N/head:pr-N`) before deep review. Submit with `gh pr review` or REST `/pulls/{n}/reviews`.

## Releases

Treat releases as user-facing product moments. Include proper notes: what shipped, why it matters, verification, links, caveats, and a concise celebratory line when appropriate.

## Safety and verification

- Confirm before sending irreversible or external side-effect actions: publishing releases, merging PRs, deleting branches, closing many issues, changing repo visibility, or writing secrets.
- Never fabricate CI status or GitHub API responses; run the command and report actual output.
- Prefer `read_file`, `search_files`, and `patch` for local code work; use terminal for `git`, `gh`, and builds.
