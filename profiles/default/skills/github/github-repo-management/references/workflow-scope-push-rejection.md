# GitHub workflow-scope push rejection

Session pattern: creating a new repo from an existing local directory with `gh repo create OWNER/REPO --source . --remote origin --push` failed because the first commit included `.github/workflows/ci.yml`, but the available GitHub token had `repo` scope and not `workflow` scope.

Observed error:

```text
remote: refusing to allow an OAuth App to create or update workflow `.github/workflows/ci.yml` without `workflow` scope
error: failed to push some refs
```

Recovery used:

```sh
git rm .github/workflows/ci.yml
git commit --amend --no-edit
git push -u origin main
```

Then, after docs were corrected to avoid claiming CI exists:

```sh
git add README.md
git commit -m "Document packaging"
git push
git tag v1.0.0
git push origin v1.0.0
gh release create v1.0.0 --repo OWNER/REPO --title "..." --notes "..."
```

Preferred future approach:

1. Before creating/pushing a repo that includes `.github/workflows`, check scopes:

```sh
gh auth status
```

2. If `workflow` is missing and the user wants CI included, refresh auth first:

```sh
gh auth refresh -h github.com -s workflow
```

3. If auth cannot be refreshed, remove or defer workflow files and update docs accordingly.

4. Verify after push:

```sh
gh repo view OWNER/REPO --json nameWithOwner,visibility,url,defaultBranchRef
gh release view TAG --repo OWNER/REPO --json url
git status --short
```
