# filepath: /echo-assistant/echo-assistant/src/config/settings.py

class Config:
    PROJECT_NAME = "Echo Assistant"
    VERSION = "1.0.0"
    DATA_PATH = "/home/carriejmeek915/echo/echo_assistant_data"
    TTS_ENGINE = "offline"  # Options: 'offline', 'online'
    MEMORY_LIMIT = 100  # Maximum number of memory entries
    NOTE_STORAGE_PATH = "/home/carriejmeek915/echo/notes_storage.json"
    SYSTEM_INFO_API = "https://api.systeminfo.com"  # Placeholder for future use
    TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
    AUTOSTART_SERVICE_NAME = "echo.service"  # Name of the systemd service for autostart
    SUPPORTED_LANGUAGES = ["en", "es", "fr"]  # Supported languages for TTS
    DEBUG_MODE = True  # Set to False in production