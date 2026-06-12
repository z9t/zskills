# Dennis Voice Convention

How to refer to the Dennis profile and the film characters in all VibeLaw
documentation, READMEs, and SOUL files.

## The Rule

- **Profile name:** `dennis` (lowercase). All Hermes commands, config keys,
  and internal references use this. Example: `hermes -p dennis chat`,
  `~/.hermes/profiles/dennis/`.

- **Film character:** "Dennis Denuto" — always written in full when quoting
  or attributing the character. Never shortened or bulk-renamed.

- **Messaging:** "More Lawrence than Dennis" — the public-facing description.
  Lawrence = Lawrence Hammill QC (the retired barrister played by Bud Tingwell
  who represents the Kerrigans pro bono and wins in the High Court).
  Dennis = Dennis Denuto (the incompetent solicitor who argues "the vibe").

- **When renaming the profile:** do targeted replacements. Do NOT run blanket
  `sed s/denuto/dennis/g` across the repo — it will turn "Dennis Denuto" into
  "Dennis Dennis". The character's full name must be preserved.

## Files Affected

| File | Convention |
|---|---|
| `README.md` | "More Lawrence than Dennis", film quote with full character name |
| `au/SOUL.md` | "You carry the name of Dennis, the incompetent solicitor..." |
| `dennis/README.md` | "The vibe of Dennis, the competence of Lawrence" |
| `install.sh` | Profile: `dennis` (lowercase) |
| `Dockerfile` | Profile: `dennis` (lowercase) |
| `sync.sh` | Target: `--dennis` |

## ASCII Art

The VibeLaw README banner uses the doom font for "VibeLaw" with no pylon or
extra decoration. The film quote appears below in plain text. ASCII art is
for the repo identity, not the profile.

## Skin

The Dennis CLI skin (`skins/dennis.yaml`) uses the SOOPBar browns-and-golds
palette. Thinking verbs: "finding the vibe", "checking Mabo", "shitting myself",
"breaking the photocopier", "resting my case". These are The Castle quotes
and references — they belong to the Dennis brand.
