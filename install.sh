#!/bin/bash
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
echo "Installing/Updating requirements..."
pip install -r requirements.txt

# 1. Autostart Entry
AUTOSTART_DIR="$HOME/.config/autostart"
mkdir -p "$AUTOSTART_DIR"
cat > "$AUTOSTART_DIR/ram_monitor.desktop" <<EOL
[Desktop Entry]
Type=Application
Exec=$SCRIPT_DIR/run_ram.sh
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
Name=RamTray
Comment=Starts RamTray in Tray
Icon=utilities-system-monitor
Categories=Utility;System;
EOL

# 2. Start Menu Entry (Applications)
APP_DIR="$HOME/.local/share/applications"
mkdir -p "$APP_DIR"
cp "$AUTOSTART_DIR/ram_monitor.desktop" "$APP_DIR/ram_monitor.desktop"

chmod +x run_ram.sh install.sh
echo "Installation complete. Added to Autostart and Applications menu."
