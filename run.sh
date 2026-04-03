#!/usr/bin/env bash
#
# Run save_current.py and show a desktop notification with the result.
# Bind this script to a keyboard shortcut via Automator, sxhkd, etc.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RESULT_FILE="/tmp/spotify_save_result.txt"

# Run the Python script
cd "$SCRIPT_DIR"

if [ -d ".venv" ]; then
    source .venv/bin/activate
    python save_current.py
    deactivate
else
    # Fall back to uv if no venv
    uv run save_current.py
fi

# Show notification (macOS)
if [ -f "$RESULT_FILE" ] && command -v osascript &>/dev/null; then
    title=$(head -n 1 "$RESULT_FILE")
    message=$(tail -n +2 "$RESULT_FILE")
    osascript -e "display notification \"$message\" with title \"$title\""
    rm "$RESULT_FILE"
fi
