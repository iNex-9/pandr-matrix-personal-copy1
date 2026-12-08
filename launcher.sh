#!/usr/bin/env bash
set -euo pipefail

APP_DIR="/home/pi/Desktop/pandr-matrix"
VENV_PYTHON="${APP_DIR}/virtual_lib/bin/python3"
ENTRY_SCRIPT="ui/mainscreencba.py"

if [ ! -d "$APP_DIR" ]; then
  echo "Error: Directory not found: $APP_DIR" >&2
  exit 1
fi

if [ ! -x "$VENV_PYTHON" ]; then
  echo "Error: Virtual environment Python not found: $VENV_PYTHON" >&2
  exit 1
fi

cd "$APP_DIR"
exec sudo -H "$VENV_PYTHON" "$ENTRY_SCRIPT" "$@"
