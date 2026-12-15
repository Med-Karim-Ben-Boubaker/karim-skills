#!/usr/bin/env bash
# Install the browser tools the use-browser skill drives: agent-browser (with its
# Chromium), opencli, and a check for ffmpeg. Skips what is already installed.
# Usage: scripts/install-browser-tools.sh [--dry-run]
set -euo pipefail

dry_run=0
for arg in "$@"; do
  case "$arg" in
    --dry-run) dry_run=1 ;;
    -h|--help) sed -n '2,4p' "$0"; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

run() {
  if (( dry_run )); then echo "would run: $*"; else "$@"; fi
}

command -v npm >/dev/null || { echo "npm is missing: install Node.js first" >&2; exit 1; }

if command -v agent-browser >/dev/null; then
  echo "agent-browser: installed ($(agent-browser --version))"
else
  run npm i -g agent-browser
  run agent-browser install
fi

if command -v opencli >/dev/null; then
  echo "opencli: installed ($(opencli --version))"
else
  run npm i -g @jackwener/opencli
fi

if command -v ffmpeg >/dev/null; then
  echo "ffmpeg: installed"
else
  echo "ffmpeg: missing; video proof needs it (apt install ffmpeg, or brew install ffmpeg)"
fi

echo "opencli also needs its Browser Bridge extension in your Chrome, added by hand; 'opencli doctor' checks it."
