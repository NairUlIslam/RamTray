#!/bin/bash
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Wait a few seconds for tray to be ready if booting
if [ "$1" != "now" ]; then
    sleep 5
fi

source venv/bin/activate
# Standard PyQt6 environment variable to ensure it works on X11 if needed
export QT_QPA_PLATFORM=xcb
python main.py
