#!/usr/bin/env bash
set -e
USER_SERVICE_DIR="$HOME/.config/systemd/user"
mkdir -p "$USER_SERVICE_DIR"
cp "$(dirname "$0")/systemd/echo.service" "$USER_SERVICE_DIR/echo.service"
systemctl --user daemon-reload
systemctl --user enable --now echo.service
echo "Installed and started user service: echo.service"

# Create a directory for the service if it doesn't exist
mkdir -p ~/.config/autostart

# Create a .desktop file for the echo assistant
cat <<EOL > ~/.config/autostart/echo-assistant.desktop
[Desktop Entry]
Type=Application
Exec=python3 /home/carriejmeek915/echo/echo-assistant/src/echo.py
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
Name=Echo Assistant
Comment=Start the Echo Assistant on login
EOL

echo "Autostart configuration for Echo Assistant has been set up."