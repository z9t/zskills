# Standalone Playwright Setup Fallback

Use this when the bundled `scripts/full-page-shot.mjs` helper is available but the current working directory cannot resolve Playwright or the browser binary is not installed.

## Symptoms

```text
Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'playwright' imported from .../full-page-shot.mjs
```

or:

```text
browserType.launch: Executable doesn't exist ...
Looks like Playwright was just installed or updated.
Please run: npx playwright install
```

These are setup-state failures, not capture failures. Fix the local Playwright environment and retry.

## Fast fallback recipe

```sh
mkdir -p /tmp/fullpage-capture
cd /tmp/fullpage-capture
npm init -y >/dev/null
npm install playwright >/dev/null
npx playwright install chromium
cp /Users/max/.hermes/profiles/browserqa/skills/browser-qa/full-page-screenshot/scripts/full-page-shot.mjs ./full-page-shot.mjs
node ./full-page-shot.mjs 'http://127.0.0.1:8796' \
  --out /Users/max/Desktop/full-page-8796.jpg \
  --format jpeg \
  --quality 82 \
  --dpr 2 \
  --settle-ms 500
```

## Verification

```sh
file /Users/max/Desktop/full-page-8796.jpg /Users/max/Desktop/full-page-8796.json
du -h /Users/max/Desktop/full-page-8796.jpg /Users/max/Desktop/full-page-8796.json
```

Expected metadata shape:

- `page.finalUrl`
- `page.scrollWidth` / `page.scrollHeight`
- `screenshot.path`, `format`, `quality`, `deviceScaleFactor`
- `animation.likelyAnimated`
- `elapsedMs`

## Notes

- Prefer a project-local Playwright install when the target repo already has one.
- Use the temp project fallback for one-off screenshots when no repo dependency exists.
- Do not record the original missing-package error as a durable limitation; the durable lesson is the setup fallback above.
