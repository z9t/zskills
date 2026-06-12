# rclone for Google Drive — Quick Reference

## When to use rclone vs google_api.py

| Task | rclone | google_api.py |
|------|--------|---------------|
| List files | fast, reliable | slower |
| Download files | yes, works | yes |
| Upload files | only if scope is `drive`, not `drive.readonly` | yes, full drive scope |
| Search by content | no | yes |
| Create/update Sheets/Docs | no | yes |
| Gmail, Calendar | no | yes |

## Current rclone config on this machine

Remote name: `gdrive`
Token scope: `drive.readonly` — **uploads will fail until scope is upgraded**

Check:
```bash
rclone config dump  # shows token and scope
rclone lsf gdrive: --max-depth 1  # quick connectivity test
```

## Fixing upload scope (full-drive token)

If rclone uploads fail with:
```
ACCESS_TOKEN_SCOPE_INSUFFICIENT
```

The token was created with `drive.readonly` scope. To fix:

**Option A — Non-interactive (preferred):**
1. Delete the broken remote: `rclone config delete gdrive`
2. Re-create with full scope:
   ```bash
   rclone config create gdrive drive \
     scope https://www.googleapis.com/auth/drive \
     config_is_local false
   ```
3. It will open browser OAuth — approve and you're done.
4. Verify: `rclone copy /tmp/test.txt gdrive:Test/`

**Option B — Use google_api.py token:**
The google_api.py skill token at `~/.hermes/google_token.json` has full drive scope.
You can point rclone at it, but this requires manual token JSON construction and is
error-prone — easier to just redo Option A.

## Common rclone commands

```bash
# List root
rclone lsf gdrive:

# List folder
rclone lsf "gdrive:Folder Name/Subfolder/"

# Download folder (dry-run first!)
rclone copy "gdrive:Research/AI_Research/" /local/path/ --dry-run
rclone copy "gdrive:Research/AI_Research/" /local/path/

# Upload
rclone copy /local/file.pdf gdrive:Research/

# Sync (careful — this deletes on destination if source is missing)
rclone sync /local/folder/ gdrive:Remote/Folder/ --dry-run

# Delete
rclone delete "gdrive:Folder/file.pdf"

# Check size of remote folder
rclone size gdrive:Research/
```

## Paths with spaces

Always quote paths containing spaces — both in shell and in rclone remote paths:
```
gdrive:"Folder Name/"       # quotes around the path part
gdrive:Folder\ Name/        # or escape spaces
```

## Performance tips

- Use `--transfers 4 --checkers 8` for faster large folder syncs
- Use `--drive-chunk-size 64M` for large files
- Add `--log-level NOTICE` to silence the excessive INFO output on large operations
