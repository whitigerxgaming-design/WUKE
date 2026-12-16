#!/usr/bin/env bash
cd "$(dirname "${BASH_SOURCE[0]}")"
if [[ -x ./.venv/bin/python3 ]]; then
  exec ./.venv/bin/python3 wuke.py "$@"
fi
exec python3 wuke.py "$@"