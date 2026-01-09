import os

def setup_autostart():
    autostart_file = os.path.expanduser("~/.config/autostart/echo-assistant.desktop")
    with open(autostart_file, 'w') as f:
        f.write("[Desktop Entry]\n")
        f.write("Type=Application\n")
        f.write("Exec=python3 /path/to/your/echo-assistant/src/echo.py\n")
        f.write("Hidden=false\n")
        f.write("NoDisplay=false\n")
        f.write("X-GNOME-Autostart-enabled=true\n")
        f.write("Name=Echo Assistant\n")
        f.write("Comment=Start Echo Assistant on login\n")

if __name__ == "__main__":
    setup_autostart()