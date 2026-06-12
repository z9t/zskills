# iTerm2 Dynamic Profiles for Hermes — Correct Pattern

## DO NOT use `Initial Text` with `/skin`
Slash commands need an active REPL. Setting `Initial Text: /skin name` injects text before Hermes loads — it doesn't apply.

## Correct: `display.skin` in config.yaml
Set `display.skin: skin_name` in the profile's `~/.hermes/profiles/<name>/config.yaml`.
Hermes loads skins at startup from `~/.hermes/skins/<name>.yaml`.

## iTerm2 Profile JSON Template
```json
{
  "Profiles": [
    {
      "Name": "profile-name",
      "Guid": "hermes-profile-name",
      "Command": "profile-alias",
      "Tab Color": {
        "Red Component": 0.5, "Green Component": 0.5, "Blue Component": 0.5,
        "Alpha Component": 1.0, "Color Space": "sRGB"
      },
      "Tags": ["hermes"],
      "Custom Directory": "Recycle"
    }
  ]
}
```

- File goes in: `~/Library/Application Support/iTerm2/DynamicProfiles/hermes-<name>.json`
- `Command`: the wrapper alias in `~/.local/bin/` (e.g. `clim`, `eva`, `cass`)
- Tab Color: convert hex to float by dividing each channel by 255
- No `Initial Text` field

## Wrapper Script Template
```sh
#!/bin/sh
exec hermes -p profile_name "$@"
```
Location: `~/.local/bin/profile_name` — executable, in PATH.
