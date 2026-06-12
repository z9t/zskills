# skills.sh Interop Notes

## What happened

A user provided skills.sh URLs such as:

```text
https://www.skills.sh/leonxlnx/taste-skill/design-taste-frontend
https://www.skills.sh/leonxlnx/taste-skill/high-end-visual-design
```

A direct Hermes install of the skills.sh page can fail because the URL is an HTML registry page, not necessarily a raw `SKILL.md` file.

## Pattern A: resolve to raw GitHub SKILL.md

If the repo exposes a normal skill path, install the raw file directly:

```bash
hermes --profile designer skills install \
  https://raw.githubusercontent.com/Leonxlnx/taste-skill/main/skills/taste-skill/SKILL.md \
  --name design-taste-frontend \
  --force
```

Use this when GitHub contains an obvious `skills/<dir>/SKILL.md` mapping.

## Pattern B: use the skills.sh install snippet

If the page shows a snippet like:

```text
npx skills add https://github.com/leonxlnx/taste-skill --skill high-end-visual-design
```

Run it non-interactively and copy into agent directories:

```bash
npx --yes skills add https://github.com/leonxlnx/taste-skill \
  --skill high-end-visual-design \
  --copy -g -y
```

Verify the output includes the active Hermes profile path:

```text
~/.hermes/profiles/designer/skills/high-end-visual-design
```

Then verify the file:

```bash
test -f /Users/max/.hermes/profiles/designer/skills/high-end-visual-design/SKILL.md
```

## Reporting

Keep the final response short:

```text
Installed.

Skill:
<name>

Path:
/Users/max/.hermes/profiles/designer/skills/<name>/SKILL.md
```

Mention fallbacks only if useful: direct skills.sh failed, so the GitHub/raw or npx installer path was used.
