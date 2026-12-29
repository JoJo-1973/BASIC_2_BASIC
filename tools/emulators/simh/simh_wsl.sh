#!/bin/bash
# Runs inside WSL (Ubuntu). First run: builds altairz80 in ~/simh from a copy of the project's Open-SIMH folder.
# Usage (from Windows): simh_wsl.bat 8k20 [--auto] [--log file]
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../external/Open-SIMH"
BIN="$HOME/simh/BIN/altairz80"
if [ ! -x "$BIN" ]; then
  command -v make >/dev/null && command -v gcc >/dev/null && command -v python3 >/dev/null || {
    echo "Missing tools. Run once in Ubuntu: sudo apt update && sudo apt install -y build-essential python3"; exit 1; }
  [ -d "$SRC" ] || { echo "Open-SIMH folder not found: $SRC"; exit 1; }
  echo "First run: building altairz80 (about 2 minutes)..."
  rm -rf "$HOME/simh"; cp -r "$SRC" "$HOME/simh"
  (cd "$HOME/simh" && make altairz80 >build.log 2>&1) || { echo "Build failed, see ~/simh/build.log"; exit 1; }
fi
export SIMH_BIN="$BIN"
exec python3 -B "$HERE/simh_play.py" "$@"
