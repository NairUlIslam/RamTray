# RamTray

A minimal system tray application to monitor RAM usage on Linux.

## Features
- RAM usage percentage in the system tray.
- Dashboard overlay showing exact usage and total capacity.
- Matte dark theme with status-based colors.

## Installation
1. Move the folder to your preferred location.
2. Run the installation script:
   ```bash
   ./install.sh
   ```
   This sets up a virtual environment and adds the tool to your autostart.

## Usage
- **Toggle Overlay**: Click the tray icon to show/hide the dashboard.
- **Menu**: Right-click for options and "Quit".
- **Launch**: Run `./run_ram.sh now` to start immediately.

## Uninstallation
1. Quit the application from the tray.
2. Remove the autostart entries:
   ```bash
   rm ~/.config/autostart/ram_monitor.desktop
   rm ~/.local/share/applications/ram_monitor.desktop
   ```
3. Delete the application folder.

## Requirements
- Python 3.x
- PyQt6
- psutil
