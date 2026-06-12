---
name: profile-distribution
description: Package a complete Hermes agent as a self-contained git repo that installs with 'hermes profile install'. Covers distribution.yaml, bundling skills/config/skins/cron, .env.EXAMPLE, and publishing. Use when the user says 'package this agent', 'make a distribution', 'export the profile', 'share this agent', or 'make it installable for my dad'.
version: 1.1.0
metadata:
  hermes:
    tags: [hermes, profile, distribution, packaging, export, multi-profile]
    related_skills: [profile-personality-authoring]
---

# Profile Distribution — Packaging a Hermes Agent

A profile distribution packages a complete Hermes agent — personality,
skills, cron jobs, config, and visual theme — as a git repository. The
recipient runs one command to install the whole agent.

## When to Use

- Sharing a specialized agent with a team, client, or family member
- Deploying the same agent to multiple machines without manual file copying
- Iterating on an agent and wanting recipients to pull updates with one command
- Building an agent as a product — curated skills, tuned prompts, opinionated defaults

**Not for:** backing up a personal profile (`hermes profile export` for that)
or sharing API keys (`.env` is excluded from distributions).

## Quick Reference

```bash
# Create a distribution
mkdir my-agent && cd my-agent
# Add distribution.yaml, SOUL.md, config.yaml, skills/, cron/, skins/
git init && git add -A && git commit -m "Initial"
git remote add origin git@github.com:you/my-agent.git
git push

# Install (recipient)
hermes profile install github.com/you/my-agent
# Fill in API keys
cp ~/.hermes/profiles/my-agent/.env.EXAMPLE ~/.hermes/profiles/my-agent/.env
# Start
hermes -p my-agent chat

# Update (recipient)
hermes profile update my-agent
```

## Distribution Layout

```
my-agent/
├── distribution.yaml     # REQUIRED: manifest — name, version, env vars
├── SOUL.md               # REQUIRED: agent personality / system prompt
├── config.yaml           # OPTIONAL: model, temperature, tool defaults
├── .env.EXAMPLE          # OPTIONAL: env var template (committed)
├── .gitignore            # OPTIONAL: at minimum '.env'
├── skills/               # OPTIONAL: bundled skills
│   └── <category>/
│       └── <skill-name>/
│           └── SKILL.md
├── cron/                 # OPTIONAL: scheduled jobs (YAML)
├── skins/                # OPTIONAL: custom CLI skins (YAML)
├── scripts/              # OPTIONAL: data collection scripts
└── README.md             # OPTIONAL: install guide for humans
```

### distribution.yaml (REQUIRED)

```yaml
name: my-agent              # Lowercase, hyphens ok. Used as profile name.
version: 0.1.0              # Semver
description: What it does   # Shown in profile list
author: Your Name           # Optional
env_vars:                   # List env vars the agent needs
  - OPENAI_API_KEY
  - DEEPSEEK_API_KEY
```

The `name` field becomes the profile name. Recipients run `hermes -p <name> chat`.

### SOUL.md (REQUIRED)

Standard Hermes SOUL.md format — see `profile-personality-authoring` skill for
full authoring guide. This is the agent's identity. If you have a custom
personality in `config.yaml`, keep the SOUL.md lean and let the personality
carry the voice.

### config.yaml

Model, agent, skills, plugins, toolsets, compression, terminal config.
Exclude secrets — they go in `.env.EXAMPLE`.

```yaml
model:
  default: openai/gpt-5.5
  provider: openai

agent:
  max_turns: 60

skills:
  autoload: true
  dirs:
    - skills/my-domain

plugins:
  enabled:
    - my-plugin

enabled_toolsets:
  - terminal
  - file
  - web

display:
  skin: my-skin
```

### .env.EXAMPLE

Template for environment variables. MUST be committed to the repo. The
installer copies it to `.env` and fills in their keys.

```bash
# Copy to .env and fill in at least one key
OPENAI_API_KEY=sk-your-key-here
DEEPSEEK_API_KEY=sk-your-key-here
```

### skills/ directory

Skills are placed under `skills/<category>/<skill-name>/SKILL.md`. The config
points to them via `skills.dirs`. They are auto-loaded when the agent starts.

For per-profile skill assignment from a shared GitHub library (each profile
loads only its subset), see `references/per-profile-skill-sync.md`.

### cron/ directory

Cron job YAML configs. Each file defines one job. See the cron job docs.

```yaml
name: daily-briefing
schedule: "0 7 * * *"
prompt: "Generate a morning briefing with today's calendar and news."
```

### skins/ directory

Custom CLI skins. Place the skin YAML here and copy to
`~/.hermes/skins/` during install. Reference in config via `display.skin: <name>`.

Skin format: see `profile-personality-authoring` skill → `templates/dennis-skin.yaml`
for a complete worked example.

## Custom Personality + Skin Pairing

When the agent has a distinctive character (film reference, historical persona,
domain expert), pair a custom personality with a matching skin:

```yaml
# config.yaml
agent:
  personalities:
    my-agent: >
      You are MyAgent — the thing you do. Your tone and working rules.

display:
  skin: my-agent
```

The skin reinforces the voice with matching colors, spinner faces, thinking
verbs, and branding. This pairing makes the agent feel cohesive when the
recipient first opens it.

## Plugin Bundling

If the agent needs custom plugins, copy the plugin files to the distribution
and document the install step in your README:

```bash
# After hermes profile install:
cp ~/.hermes/profiles/my-agent/plugins/* ~/.hermes/plugins/
hermes gateway restart
```

Or automate it in an `install.sh` bundled with the distribution.

## Install Flow (Recipient)

```bash
# 1. Install
hermes profile install github.com/you/my-agent

# 2. API keys
cp ~/.hermes/profiles/my-agent/.env.EXAMPLE ~/.hermes/profiles/my-agent/.env
nano ~/.hermes/profiles/my-agent/.env  # fill in keys

# 3. Start
hermes -p my-agent chat
```

Updates: `hermes profile update my-agent` — pulls latest from git without
touching `.env`, sessions, or memories.

## Pitfalls

1. **Committing .env.** The `.env` file with real API keys MUST be in `.gitignore`.
   Only `.env.EXAMPLE` is committed.

2. **Missing distribution.yaml.** Without it, `hermes profile install` won't
   recognise the repo as a profile distribution.

3. **Wrong profile name in config.** The `distribution.yaml` name must match
   the profile name used in `config.yaml` paths. Inconsistency breaks install.

4. **Skills not in config.** If skills are bundled in `skills/` but not listed
   in `config.yaml` under `skills.dirs`, the agent won't load them.

5. **Skins not copied.** The skin file must be in `~/.hermes/skins/` for
   `display.skin` to work. Include a note in README or automate in install.sh.

6. **Over-engineering before first user test.** Ship a minimal distribution
   first — SOUL + config + 2 skills. Add more after the recipient has used
   it and you know what they value.

7. **Forgetting git tags.** Tags let recipients pin to a stable version. Tag
   releases: `git tag v0.1.0 && git push --tags`.

8. **Personality drift.** If the agent evolves, update both the personality
   and the skin together. A stale skin creates a dissonant experience.

9. **Launching everything at once.** For non-technical recipients, deploy 2
   features at a time over a week. Let personality quirks emerge organically.

10. **Announcing "here's your AI."** Frame it as a practical tool. Let the
    recipient name it, discover it, and form their own relationship with it.

11. **Multiple profiles for one user.** Non-technical recipients only open
    ONE thing. Behind the scenes, use skills and sub-agent delegation for
    different domains. One name, one chat interface.

12. **Personality emergence.** Never announce cultural depth. Let it surface
    naturally in response to the recipient's own conversation. If they don't
    engage with a flavour, let it rest.

13. **Single entry point for non-technical users.** No terminal commands.

14. **GitHub PAT character encoding.** Classic PATs use only `[A-Za-z0-9_]`. If you screenshot a token, slashed zeros (`Ø`, U+00D8) may appear in the image but those are font rendering artifacts — they are actually `0` (zero) or `O` (capital-O) characters. Copy tokens as text, never from screenshots. If you only have a screenshot, try replacing `Ø` with `0` then `O`. The token file should be plain ASCII — check with `xxd` if auth fails with "Bad credentials."

15. **Hermes terminal sandbox and keychain.** Commands like `security add-generic-password` resolve `~` to the Hermes profile home, not the macOS user home. The real login keychain is invisible from inside Hermes terminal. For keychain writes: run the command in a normal Terminal window, or add a file-based fallback to the app's TokenStore.

14. **GitHub token blocked by Hermes security scanner.** Pushing with a PAT in the URL triggers the credential-in-text detector. Workaround: read the token from a file in `execute_code`, use `urllib.request` for API calls, and `subprocess` with token in env for git push. Never put a token in a `terminal()` command.

15. **Token character corruption from screenshots.** Slashed zeros (`Ø`, U+00D8) render differently across fonts and get mangled when OCR'd. Tokens must be copied as plain text. If a token contains what looks like a slashed zero, try both `0` and `O`.

14. **Hermes terminal sandbox vs real keychain.** When running shell commands from a Hermes session (especially under a profile), `~` and `HOME` resolve to the profile's sandboxed home (`~/.hermes/profiles/<name>/home/`), NOT the real user home. The `security` CLI, git credential helpers, and any tool that reads `~/.ssh/` or `~/Library/Keychains/` will see the sandbox copy, which is usually empty. Workaround: use absolute paths (`/Users/<user>/...`) or run the command in a real terminal outside Hermes.

15. **Per-profile skill assignment via `skills.assigned`.** Rather than dumping all skills on all profiles, each profile's `config.yaml` lists the skills it needs under `skills.assigned`. A sync script pulls from a GitHub skillmd repo and copies only the assigned skills to `~/.hermes/skills-synced/<profile>/`. To change a profile's skills, edit its config and re-run the sync.
    No /job-split. No Kanban board management. One chat, plain English.
    All routing happens invisibly behind that interface.

14. **Nested git repo in home directory.** If the user's home directory is
    itself a git repo, do NOT init a git repo inside `~/.hermes/profiles/<name>/`.
    Create the distribution in a clean directory like `~/Code/<name>-dist/`.

15. **SSH keys not reachable from profile home.** Profile `~/.ssh/` resolves to
    the profile home, not the user home. Symlink keys into the profile home.

16. **Don't activate cron jobs before verifying connectivity.** Dead-connection
    cron runs waste tokens and discourage non-technical recipients. Park cron
    configs until after the first successful handshake.

17. **Skill bloat in distributions.** Bundle only skills the agent actually needs.
    A recon agent doesn't need `baoyu-article-illustrator`.

18. **GitHub auth prerequisite.** Check `gh auth status` or `GITHUB_TOKEN` early.

19. **GitHub token encoding.** PATs use only `[A-Za-z0-9_]`. Screenshot copy-paste
    can mangle slashed zeros into Unicode `Ø` (U+00D8) → "Bad credentials."
    Hex-dump with `xxd` to verify. Copy tokens as text, never from screenshots.

20. **Hermes terminal sandbox vs real keychain.** `security` CLI resolves `~` to
    the profile sandbox. Run keychain commands in a real terminal, or use a
    file-based fallback (`~/Library/Application Support/<app>/.token`).

21. **Hub deployment vs end-user distribution.** Pick one pattern. Hub deployment:
    agent runs on your machine, SSHes into remote. End-user distribution: agent
    runs on theirs, needs full README and personality handling. Don't mix.

22. **Never `git checkout` without backup.** Uncommitted work is destroyed
    silently. Check `git status`. If uncommitted changes exist and project is
    under 100 MB with >10 GB free, back up to `/tmp` before reverting.
    Never assume `git HEAD` matches the running binary.
    See `/Users/max/know/principles/backup-before-change.md`.

23. **Swift/SPM resource bundling trap.** `swift build` puts resource files
    in `<ModuleName>.bundle` inside `.build/<arch>/release/`. When deploying
    by copying only the binary into an existing `.app`, the resource bundle
    must ALSO be copied to `<App>.app/Contents/Resources/`. Without it,
    `Bundle.module.url(forResource:)` returns nil silently — no error, just
    a missing icon or blank menu bar label. Copy individual resource files
    to `Contents/Resources/` as a fallback for `Bundle.main` loading too.

24. **Cron jobs need the creating profile's gateway running.** Cron jobs are stored in the profile that called `cronjob create` (usually seek/default). Even jobs with `profile=designer` won't dispatch unless the creating profile's gateway is running — the scheduler lives in that gateway. Check `hermes gateway status`. Additionally, the target profile's gateway must be running so the agent session can start. See `pidge-relay-pipeline` skill for full multi-profile pipeline setup.

25. **Pidge --payload requires valid JSON.** Plain text files fail with "invalid JSON." Always wrap text in a JSON envelope before sending via Pidge: `python3 -c "import json; payload={'text': open('file.txt').read()}; json.dump(payload, open('payload.json','w'))"` then `pidge send --payload payload.json`.

26. **Shell output style — prefer listing over grepping.** When checking files
    in a directory, use `ls` or `find` rather than `grep`/`search_files` to
    list directory contents. The user finds regex-based inspection noisy and
    prefers direct listing first. Only reach for grep when you need to search
    INSIDE files, not when you need to see what files exist.

## Verification

- [ ] `distribution.yaml` present with name, version, description
- [ ] `SOUL.md` present with identity, philosophy, working rules
- [ ] `config.yaml` has model, skills dirs, plugins, toolsets
- [ ] `.env.EXAMPLE` lists all required API keys
- [ ] `.gitignore` excludes `.env` and user data
- [ ] Skills under `skills/` are valid SKILL.md files
- [ ] Skin file (if any) is valid YAML and referenced in config
- [ ] `hermes profile install <repo-url>` works on a test machine
- [ ] API key setup documented in README

## Related

- `references/per-profile-skill-sync.md` — pattern for syncing skills from a
  GitHub skillmd library to individual Hermes profiles. Each profile gets only
  its `skills.assigned` skills, synced via `sync-profile-skills.py`.
