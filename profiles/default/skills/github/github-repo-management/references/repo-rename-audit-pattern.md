# Repo rename audit pattern

Use this when a GitHub repo has been renamed, especially when the local checkout, package/module names, scripts, docs, MCP configs, and agent skills may still mention the old name.

## Core lesson

Separate three migrations. Do not collapse them into one global search/replace.

1. GitHub repository rename
   - Update the local remote.
   - Verify the renamed repo exists.
   - This is usually safe because GitHub redirects old URLs.

2. Local checkout folder rename
   - Move the directory only after checking the target path does not already exist.
   - Patch hardcoded absolute paths in docs, plugin READMEs, MCP config examples, SkillMD templates, and installed skill docs.
   - Then run validation and smoke tests from the new absolute path.

3. Internal package/API rename
   - Treat package/module/db/script names as a real API migration.
   - Do not blindly rename imports such as `core.regionaliser`, script names such as `regionaliser_mcp.py`, or data files such as `regionaliser.sqlite` during a folder-only pass.
   - Do this only with a dedicated migration and tests.

## Preferred script-first workflow

After GitHub rename:

```bash
cd /path/to/checkout
git remote set-url origin git@github.com:OWNER/NEW-NAME.git
gh repo view OWNER/NEW-NAME --json nameWithOwner,url,defaultBranchRef
git remote -v
```

Audit before edits:

```bash
/Users/max/Code/skillmd/library/scripts/repo-rename-audit/repo-rename-audit.py \
  /path/to/checkout \
  --old OLD-NAME \
  --new NEW-NAME \
  --old-url https://github.com/OWNER/OLD-NAME \
  --new-url https://github.com/OWNER/NEW-NAME \
  --old-path /old/absolute/path \
  --new-path /new/absolute/path
```

Use `--apply` only for exact docs/URL/path replacements that are in scope. Prefer small targeted replacement scripts for absolute paths rather than renaming every token.

## Folder-only migration checklist

- `mv /old/path /new/path`
- patch hardcoded absolute path refs in repo docs/plugin docs/skill docs
- patch SkillMD template refs if installed skills are generated from SkillMD
- reinstall or refresh installed agent skills if the skill installer is part of the repo
- deploy/restart SkillMD if templates changed
- run the project verifier from the new path
- smoke any absolute-path MCP/plugin command from the new path
- commit only intended text changes; revert rebuilt binary artifacts unless they intentionally changed

## Communication note

When the user says they have already renamed the GitHub repo or is about to do it, move quickly. First fix the remote and run the audit; do not spend time explaining generic rename theory before acting. Confirm exact spelling (`localiser`, not `localizer`) before writing commands.
