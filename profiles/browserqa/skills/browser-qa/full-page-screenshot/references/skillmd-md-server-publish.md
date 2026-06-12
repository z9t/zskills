# Publishing Full-Page Screenshot Updates to the SkillMD MD Server

Use this when the browser-qa `full-page-screenshot` skill has been improved locally and the user asks to push it to the md server / SkillMD server.

## Context

The Hermes browserqa skill is singular and profile-local:

```text
~/.hermes/profiles/browserqa/skills/browser-qa/full-page-screenshot/
```

The SkillMD library skill uses the established plural id for compatibility:

```text
~/Code/skillmd/library/skills/full-page-screenshots/
```

The remote md server reads from:

```text
/srv/skillmd/library/skills/full-page-screenshots/
```

## Update Workflow

1. Copy the local `SKILL.md` content into the SkillMD library skill, but preserve the SkillMD id:
   - local: `name: full-page-screenshot`
   - SkillMD: `name: full-page-screenshots`
2. Copy bundled helper scripts, especially:
   - `scripts/full-page-shot.mjs`
3. Adjust any profile-local absolute helper path in the SkillMD copy to the server/library path or to a relative `scripts/...` path.
4. Run SkillMD preflight from `~/Code/skillmd`:
   ```sh
   bin/skillmd-health
   bin/skillmd-bp --quiet --write-queue || true
   ```
   `skillmd-health` must pass. `skillmd-bp` is advisory unless the deploy wrapper blocks.
5. Deploy and restart:
   ```sh
   bash scripts/deploy.sh --restart
   ```
6. Verify remote presence:
   ```sh
   ssh Z 'test -f /srv/skillmd/library/skills/full-page-screenshots/SKILL.md && test -f /srv/skillmd/library/skills/full-page-screenshots/scripts/full-page-shot.mjs && systemctl is-active skillmd.service'
   ```

## Pitfalls

- Do not create a new narrow SkillMD skill id unless the class changes. Keep using `full-page-screenshots` on SkillMD so existing profiles and consumers continue to resolve it.
- Do not treat existing unrelated `skillmd-bp` review queue items as blockers if `scripts/deploy.sh` allows deployment; report them as advisory.
- Do not push only `SKILL.md` when helper scripts changed. The SkillMD deployment rsyncs the whole `library/` tree, so include `scripts/` in the local library before deploy.
