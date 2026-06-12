#!/usr/bin/env bash
set -euo pipefail

profile="${1:-}"
name_override="${2:-}"

if [[ -z "$profile" ]]; then
  echo "usage: scripts/install-profile.sh <profile> [install-name]" >&2
  exit 2
fi

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
src="$root/profiles/$profile"

if [[ ! -f "$src/distribution.yaml" ]]; then
  echo "No distribution.yaml at $src" >&2
  exit 1
fi

if [[ -n "$name_override" ]]; then
  hermes profile install "$src" --name "$name_override" --yes
else
  hermes profile install "$src" --yes
fi
