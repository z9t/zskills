# Regionaliser local CLI/API pattern — 2026-05

Session learning from extending `/Users/max/Code/regionaliser` after AU/US/UK/CA data expansion.

## Durable pattern

For regional voice packs, keep the basic transformation path deterministic and local:

1. Compile region CSVs into a local SQLite DB.
2. Expose a CLI that accepts either argv text or stdin.
3. Expose the same engine as a Python API.
4. Have generated skills call or recommend that API as a first-pass baseline.
5. Reserve AI/judgement for nuanced edits: class, generation, subregion, anti-trope checks, and avoiding caricature.

## Useful CLI/API shape

CLI options that fit this class of task:

- `--region au/us/uk/ca`
- `--register neutral/casual/conversational/social-business/formal/institutional`
- `--generation`
- `--subregion`
- `--class` / `class_layer` in Python, because `class` is reserved
- `--setting`
- `--density none/light/medium/high`
- `--json`
- `--output <file>`

Input/output contract:

- Text argument(s) become the input string.
- If no text args are present, read stdin.
- Default output is transformed text to stdout.
- `--json` emits `{text, region, changes, notes}`.
- `--output` writes the rendered output to a file.

Python shape:

```python
from core.regionaliser import regionalise

text = regionalise(
    "I walked on the sidewalk to the gas station.",
    region="au",
    register="casual",
    density="light",
)
```

## Engine design notes

- Use deterministic spelling/vocabulary substitutions and conservative register rewrites for the basic version.
- Sort replacements longest-first so phrases like `gas station` beat shorter component words.
- Preserve case during replacements.
- Track changes as structured data for explainability.
- Do not auto-insert class/sociolect markers unless the data supports safe, respectful substitutions.
- Treat `density` as a hard restraint mechanism; `light` should add at most one vernacular seasoning item.

## Generated skill guidance

Generated region skills should include a `Local CLI / API` section saying:

- use the local CLI/API for deterministic baseline edits;
- no AI/model calls in the basic version;
- use the skill tables afterwards for judgement-heavy dimensions;
- preserve quotes, names, titles, URLs, code, and official wording;
- avoid slang stuffing and tourist stereotypes.

## Verification checklist

Run all of:

```bash
python3 core/scripts/build_db.py --regions au,us,uk,ca
python3 core/scripts/validate.py
python3 core/scripts/build_skills.py --regions au,us,uk,ca
python3 -m unittest discover -s tests -q
```

Smoke test example:

```bash
python3 core/scripts/regionalise.py --region au --register casual --density light \
  "I walked on the sidewalk to the gas station and liked the color."
```

Expected class of output:

```text
I walked on the footpath to the servo and liked the colour.
```
