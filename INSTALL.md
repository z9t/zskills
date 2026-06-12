# Installing zskills Hermes profiles

## Prerequisites

- Hermes Agent with `hermes profile install` support.
- Git access to `github.com/z9t/zskills` after the repository is published.
- Required environment variables for the profile you install. Each profile's `distribution.yaml` lists the names only; secret values are not shipped.

## Install from the multi-profile repository

Current Hermes syntax accepts a git URL only when the repository root contains `distribution.yaml`. Because `z9t/zskills` carries multiple profiles, clone the repo and install the profile subdirectory you want:

```bash
git clone git@github.com:z9t/zskills.git
cd zskills
hermes profile install ./profiles/seek --yes
```

For another profile, replace `seek` with one of the names in `profiles/`:

```bash
hermes profile install ./profiles/builder --yes
hermes profile install ./profiles/qa-eval --yes
```

The source directory form is the correct current syntax for this multi-profile layout. Do not run this against the repository root:

```bash
# This will fail because the repo root is an index, not one profile distribution.
hermes profile install github.com/z9t/zskills
```

## Installing the default profile distribution

Hermes refuses to install a distribution as the built-in `default` profile. Use `--name` to install it under a non-default name:

```bash
hermes profile install ./profiles/default --name zskills-default --yes
```

## Install from an archive instead

Archives are included under `archives/` with checksums in `CHECKSUMS.sha256`.

```bash
sha256sum -c CHECKSUMS.sha256
hermes profile import archives/seek.tar.gz
```

For `default.tar.gz`, also provide an install name:

```bash
hermes profile import archives/default.tar.gz --name zskills-default
```

## Updating later

Profiles installed from a local subdirectory record that local path as their source. To update from a fresh clone, pull the repo and run:

```bash
cd zskills
git pull
hermes profile update seek --yes
```

If you installed from an archive, re-import a newer archive with the same profile name.
