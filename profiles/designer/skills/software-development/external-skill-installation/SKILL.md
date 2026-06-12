---
name: external-skill-installation
description: Use when installing third-party/community skills into Hermes or adjacent agent skill directories, especially skills.sh, GitHub skill repos, raw SKILL.md URLs, or cross-agent skill packages. Covers resolution, profile safety, verification, and protected-skill handling.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [skills, installation, skills-sh, github, profiles, community-skills]
    related_skills: [hermes-agent, hermes-agent-skill-authoring]
---

# External Skill Installation

## Overview

Use this skill when the user asks to install a skill from a web URL, skills.sh page, GitHub repository, raw `SKILL.md`, or package-manager backed skill registry. The goal is a working skill in the active Hermes profile, verified on disk, without accidentally modifying another profile or turning a community install into a permanent self-authored skill.

Community skill installs are operational tasks, not design critiques. Be quick. Resolve the source, install into the correct profile, verify `SKILL.md`, and report the exact path.

## When to Use

- User says "install this skill" and provides a `skills.sh` URL.
- User provides a GitHub repo containing one or more `skills/<name>/SKILL.md` files.
- User provides a raw `SKILL.md` URL.
- A web skill registry page shows an install command such as `npx skills add ... --skill ...`.
- You need to distinguish Hermes profile installs from global agent-skill installs.

Don't use this for authoring or editing SKILL.md content. Use `hermes-agent-skill-authoring` for that.

## Active Profile Rule

Always install into the active Hermes profile unless the user explicitly names another profile.

For CLI installs, include the profile:

```bash
hermes --profile designer skills install <id-or-url> --name <name> --force
```

For third-party `npx skills` installs, verify that the tool reports the Hermes profile path, for example:

```text
~/.hermes/profiles/designer/skills/<skill-name>
```

If it installs only to non-Hermes agent directories, copy or reinstall into the active Hermes profile rather than declaring success.

## Source Resolution Order

1. **Raw SKILL.md URL**
   - Best case. Install directly with Hermes.
   - Use `--name` if frontmatter is missing or if the user requested a specific install name.

2. **GitHub repo with a known skill path**
   - Look for `skills/<skill-name>/SKILL.md` or top-level `SKILL.md`.
   - Raw URL pattern:

```text
https://raw.githubusercontent.com/<owner>/<repo>/<branch>/skills/<skill-name>/SKILL.md
```

3. **skills.sh skill page**
   - These pages may be HTML registry pages, not direct SKILL.md sources.
   - Extract the installation snippet if present:

```text
npx skills add https://github.com/<owner>/<repo> --skill <skill-name>
```

   - Prefer the snippet when the skill is not visible as a normal `skills/<name>/SKILL.md` path in the repo.
   - If Hermes direct install of the skills.sh URL fails, do not stop; resolve the page to GitHub/raw or use the `npx skills` command.

4. **Hub identifier**
   - Use `hermes skills install <id>` when the identifier is known to the Hermes skill hub.

## skills.sh Interop Pattern

When a skills.sh page does not install directly via Hermes:

```bash
# Read the page or install snippet, then run the registry's own installer.
npx --yes skills add https://github.com/<owner>/<repo> --skill <skill-name> --copy -g -y
```

For the user's designer profile, confirm the output includes:

```text
~/.hermes/profiles/designer/skills/<skill-name>
```

Then verify the actual file exists:

```bash
test -f /Users/max/.hermes/profiles/designer/skills/<skill-name>/SKILL.md
```

See `references/skills-sh-interop.md` for a compact worked example.

## Security Scan Handling

Community installs may emit warnings such as supply-chain references to `npm install ...` commands inside a skill. Treat these as scan findings, not automatic failures.

- If the scanner verdict is safe/allowed and the user asked to install, proceed.
- Report material warnings briefly.
- Never execute setup scripts, package installs, or shell snippets from a newly installed skill unless the user asked for that setup step.
- After installation, treat hub/community skills as protected external content; don't patch them during routine session-library updates unless the user explicitly asks to maintain a forked local copy.

## Verification Checklist

- [ ] Installed into the active Hermes profile, not only another agent directory.
- [ ] `SKILL.md` exists at the reported path.
- [ ] `name:` frontmatter matches the expected skill name.
- [ ] Install output was checked for security verdicts or warnings.
- [ ] Final response includes the skill name and absolute path.
- [ ] If direct install failed, the successful fallback path is stated concisely.

## Common Pitfalls

1. **Stopping after a skills.sh URL fails in `hermes skills install`.** Many skills.sh URLs are HTML pages. Resolve the GitHub/raw URL or use the page's `npx skills add` snippet.

2. **Installing globally but not checking Hermes.** `npx skills add -g` may install to many agents. Success means the active Hermes profile path exists.

3. **Editing protected external skills.** Hub-installed and registry-installed skills are third-party artifacts. Capture installation workflow lessons in this umbrella skill, not inside the downloaded community skill.

4. **Reporting plausible success without filesystem verification.** Always verify the `SKILL.md` path before finalizing.
