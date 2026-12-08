#!/usr/bin/env bash
set -Eeuo pipefail

APP_DIR="/home/pi/Desktop/pandr-matrix"
VENV_PYTHON="${APP_DIR}/virtual_lib/bin/python3"
ENTRY_SCRIPT="ui/mainscreencba.py"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ERROR_LOG="${APP_DIR}/error_logs.txt"

log_error() {
  local timestamp
  printf -v timestamp '%(%Y-%m-%dT%H:%M:%S%z)T' -1
  local entry="[${timestamp}] ERROR launcher: $1"

  if printf '%s\n' "$entry" >> "$ERROR_LOG" 2>/dev/null; then
    return 0
  fi
  if printf '%s\n' "$entry" >> "${SCRIPT_DIR}/error_logs.txt" 2>/dev/null; then
    return 0
  fi
  printf '%s\n' "$entry" >&2
}

on_error() {
  local status=$?
  trap - ERR
  log_error "Command failed at line ${BASH_LINENO[0]} (exit ${status}): ${BASH_COMMAND}"
  exit "$status"
}
trap on_error ERR

if [ ! -d "$APP_DIR" ]; then
  log_error "Application directory not found: $APP_DIR"
  echo "Error: Directory not found: $APP_DIR" >&2
  exit 1
fi

if [ ! -x "$VENV_PYTHON" ]; then
  log_error "Virtual environment Python not found or not executable: $VENV_PYTHON"
  echo "Error: Virtual environment Python not found: $VENV_PYTHON" >&2
  exit 1
fi

cd "$APP_DIR"
if sudo -H "$VENV_PYTHON" "$ENTRY_SCRIPT" "$@"; then
  exit 0
else
  status=$?
  log_error "Application exited with status ${status}"
  exit "$status"
fi
