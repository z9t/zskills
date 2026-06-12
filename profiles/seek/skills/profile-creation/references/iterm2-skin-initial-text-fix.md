# Fixing Broken iTerm2 Profiles with /skin Initial Text

## Problem
iTerm2 Hermes profiles had `"Initial Text": "/skin <name>\n"` injected — a slash command sent as keystrokes before Hermes finishes loading. Result: skin never applies, terminal output is garbled.

## How to Check
```bash
grep -l 'Initial Text.*skin\|/skin' ~/Library/Application\ Support/iTerm2/DynamicProfiles/*.json
```

## Fix Script
Run once to strip Initial Text from all affected profiles:

```python
import json, os, glob

d = os.path.expanduser('~/Library/Application Support/iTerm2/DynamicProfiles')
for f in sorted(glob.glob(os.path.join(d, 'hermes-*.json'))):
    with open(f) as fh:
        data = json.load(fh)
    
    changed = False
    for p in data.get('Profiles', []):
        if 'Initial Text' in p and '/skin' in str(p.get('Initial Text', '')):
            del p['Initial Text']
            changed = True
    
    if changed:
        with open(f, 'w') as fh:
            json.dump(data, fh, indent=2)
```

## Proper Approach
Set `display.skin: <name>` in the profile's `config.yaml`. Hermes loads it at startup reliably. No keystroke injection needed.

## Root Config Conflict
If `~/.hermes/config.yaml` has a `skin:` directive, it overrides all profile skins. Comment it out with `# skin:` so profiles use their own.
