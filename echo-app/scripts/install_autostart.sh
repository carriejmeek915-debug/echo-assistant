#!/bin/bash

# Create a directory for the autostart configuration if it doesn't exist
mkdir -p ~/.config/autostart

# Create the .desktop file for the Echo application
cat <<EOL > ~/.config/autostart/echo.desktop
[Desktop Entry]
Type=Application
Exec=python3 /path/to/your/echo-app/src/main.py
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
Name=Echo Application
Comment=Start the Echo application on login
EOL

# Make sure to replace /path/to/your/echo-app with the actual path to your echo-app directory.