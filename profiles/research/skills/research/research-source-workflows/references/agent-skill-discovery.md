# Agent skill discovery: GitHub, skills.sh, and OpenClaw-adjacent sources

Use when the user asks whether skills already exist externally for a domain, or asks to search GitHub / skills.sh / OpenClaw-style registries before authoring local skills.

## Why this exists

Web search/extract may be unavailable or quota-limited. Do not stop at that booby trap. Use direct registry/API routes first where possible.

## Primary routes

### skills.sh search API

`skills.sh` exposes a useful unauthenticated search endpoint:

```bash
python3 - <<'PY'
import urllib.request, urllib.parse, json
terms = ['ghidra', 'reverse engineering', 'frida', 'android reverse', 'ios reverse', 'malware', 'firmware']
for term in terms:
    url = 'https://skills.sh/api/search?q=' + urllib.parse.quote(term)
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    data = json.load(urllib.request.urlopen(req, timeout=20))
    print('\n###', term)
    for s in data.get('skills', [])[:20]:
        print(f"- {s.get('id')} | installs={s.get('installs')} | source={s.get('source')}")
PY
```

Useful fields: `id`, `skillId`, `name`, `installs`, `source`.
Treat install counts as popularity signals, not quality proof.

### skills.sh page route

Skill pages are at:

```text
https://www.skills.sh/<owner>/<repo>/<skill>
```

The HTML includes an installation command and often embeds rendered `SKILL.md` content. If `https://skills.sh/...` returns 308, follow to `https://www.skills.sh/...`.

### GitHub repository search

Use `gh search repos` for broad discovery:

```bash
gh search repos 'reverse engineering skill' --limit 20
gh search repos 'ghidra skill' --limit 20
gh search repos 'android reverse skill' --limit 20
gh search repos 'ios reverse skill' --limit 20
gh search repos 'openclaw skills' --limit 20
```

### GitHub code search

Prefer `gh search code` over unauthenticated REST code search; REST code search may return 401/404 without the right auth path.

```bash
gh search code 'Ghidra filename:SKILL.md' --limit 20
gh search code 'Frida filename:SKILL.md' --limit 20
gh search code 'reverse engineering filename:SKILL.md' --limit 20
```

Do not pipe untrusted downloaded content directly into an interpreter. If parsing output, save or inspect it first.

### GitHub tree + contents API

For candidate repos, list skill paths:

```bash
gh api 'repos/OWNER/REPO/git/trees/HEAD?recursive=1' \
  --jq '.tree[] | select(.type=="blob") | .path' \
  | grep -Ei 'skill|ghidra|reverse|frida|binary|malware|android|ios|firmware'
```

Fetch a specific skill safely:

```bash
gh api 'repos/OWNER/REPO/contents/PATH/TO/SKILL.md' --jq '.content' \
  | base64 --decode > /tmp/candidate-SKILL.md
```

Then inspect frontmatter (`name`, `description`, triggers), scripts, references, and license.

## OpenClaw / similar sources

Search both direct OpenClaw indexes and skills.sh:

```bash
gh search repos 'openclaw skills' --limit 20
# Common high-signal indexes found in June 2026:
# - VoltAgent/awesome-openclaw-skills
# - LeoYeAI/openclaw-master-skills
# - alphaonedev/openclaw-graph
```

OpenClaw collections can be huge and noisy. Mine by domain terms instead of browsing manually.

## Triage criteria

For each candidate record:

- repo URL and star count
- skill path and raw URL
- skills.sh install count if present
- domain lane: core RE, Ghidra, Android, iOS, Frida, malware, firmware, protocol/web, binary diffing, etc.
- key tools named
- whether it has scripts/references, or only a thin prompt
- likely import mode: direct import, adapt with safety edits, reference only, skip

## Security and quality cautions

- Many reverse-engineering skills are CTF/offensive or bypass-oriented. Preserve defensive analysis value but remove unscoped abuse instructions before local import.
- New skill repos may be AI-generated. Review before trusting.
- Install counts and stars are signals, not validation.
- Do not execute scripts from candidate skills during discovery. Read first, then decide.
- Prefer class-level local umbrellas. Use external narrow skills as references or support material unless they are genuinely reusable as-is.

## Example output shape

```text
Core Ghidra:
- owner/repo/path — focus, installs/stars, import recommendation

Android:
- owner/repo/path — focus, tools, import recommendation

Gaps:
- BinDiff/WARP/ghidriff: no strong standalone skill found; author locally.
```
