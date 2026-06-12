# Local Google Drive/iCloud fallback for recovery-document searches

Use this when a user urgently needs to find a recovery phrase, recovery kit, key backup, PDF, or similar secret-bearing document and Google Workspace API auth is unavailable or stale.

Principles:
- Do not print recovery phrases, seed words, private keys, or full secret material back to the user. Report file locations and verification status only.
- Prefer read-only searches: filenames, Spotlight metadata/content hits, Drive local mounts, and iCloud local mounts.
- Treat user-provided phrase fragments as verification probes, not as content to echo.

Common local roots on macOS:
- Google Drive for desktop:
  - `~/Library/CloudStorage/GoogleDrive-*`
  - `~/Google Drive`
  - `~/Library/Application Support/Google/DriveFS/*/content_cache`
- iCloud Drive:
  - `~/Library/Mobile Documents/com~apple~CloudDocs`
  - `~/Library/Mobile Documents`

Useful reusable script:

```bash
python "$SKILL_DIR/scripts/local_drive_secret_search.py" \
  --terms proton protonmail recovery phrase z9t@pm.me z9t@protonmail.com \
  --max-results 100

# Optional: verify user-provided phrase fragments without printing them.
python "$SKILL_DIR/scripts/local_drive_secret_search.py" \
  --terms proton recovery phrase \
  --phrase "USER PROVIDED FRAGMENT" \
  --max-results 50
```

Useful manual Spotlight probes:

```bash
# Search all indexed locations for likely recovery files.
mdfind 'proton recovery'
mdfind 'proton-recovery-phrase'
mdfind 'recovery phrase'
mdfind 'z9t@pm.me'
mdfind 'z9t@protonmail.com'

# Limit to iCloud or Google Drive local mounts.
mdfind -onlyin "$HOME/Library/Mobile Documents/com~apple~CloudDocs" 'proton recovery'
mdfind -onlyin "$HOME/Library/CloudStorage" 'proton recovery'
```

Verification pattern without exposing secrets:
1. Clarify whether any supplied phrase is the target secret or merely an example of what the target looks like. Do not overfit to a newly generated sample account when the user is seeking an older account.
2. Search by likely filename/content terms (`proton`, `protonmail`, `recovery`, `recover`, `phrase`, account/provider aliases such as both `@pm.me` and `@protonmail.com`).
3. If the user gives a target time window, rank candidates by modification/creation year and downrank obvious recent sample artifacts.
4. Search exact user-provided fragments with Spotlight only when they are target verification probes.
5. Report whether each candidate matches `phrase_1`, `phrase_2`, etc.; do not print the fragments.
6. Report path, size, modification time, and a short checksum prefix for disambiguation.

Example candidate verification shape:

```bash
python3 - <<'PY'
import os, subprocess, hashlib, json
candidates = ['/path/to/candidate.pdf']
phrases = ['user provided fragment one', 'user provided fragment two']
rows = []
for p in candidates:
    row = {'path': p, 'exists': os.path.exists(p)}
    if os.path.exists(p):
        st = os.stat(p)
        row.update(size=st.st_size, mtime=st.st_mtime)
        with open(p, 'rb') as f:
            row['sha256_prefix'] = hashlib.sha256(f.read()).hexdigest()[:12]
        row['phrase_hits'] = {}
        for i, ph in enumerate(phrases, 1):
            q = subprocess.run(['mdfind', '-onlyin', os.path.dirname(p), ph], text=True, capture_output=True)
            row['phrase_hits'][f'phrase_{i}'] = p in q.stdout.splitlines()
    rows.append(row)
print(json.dumps(rows, indent=2))
PY
```

If Google API auth is stale but token/client-secret files exist, avoid saving a negative rule. The durable workflow is: try normal Google Workspace API, then fall back to local Drive mounts and Spotlight for read-only discovery while telling the user API auth needs reauthorization for cloud-only Gmail/Drive search.
