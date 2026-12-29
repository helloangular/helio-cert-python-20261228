#!/usr/bin/env bash
# The delivery workflow runs this file. It uses its own environment, so the runner's Python is not changed.
set -euo pipefail
cd "$(dirname "$0")/.."
venv="$(mktemp -d)"
trap 'rm -rf "$venv"' EXIT
python3 -m venv "$venv"
"$venv/bin/python" -m pip install --quiet --disable-pip-version-check --requirement requirements.txt
"$venv/bin/python" -m unittest discover --start-directory tests --top-level-directory . --verbose
