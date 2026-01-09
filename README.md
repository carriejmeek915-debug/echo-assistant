# Echo Assistant

## Overview
The Echo Assistant is a voice-activated assistant that enhances user interaction through memory, simple commands, and offline voice text-to-speech capabilities. It is designed to run automatically on system startup and provides a clean and organized project structure for stability and maintainability.

## Features
- **Memory Management**: Stores and retrieves user data and interactions to enhance responses.
- **Simple Commands**: Responds to commands such as:
  - Get current time
  - Provide system information
  - Manage notes
- **Offline Voice Text-to-Speech**: Converts text responses into speech without requiring an internet connection.
- **Automatic Startup**: Configured to run automatically on laptop boot.

## Project Structure
```
echo-assistant
├── src
│   ├── echo.py                # Main entry point for the Echo Assistant
│   ├── core                   # Core functionalities
│   │   ├── __init__.py
│   │   ├── memory.py          # Memory management
│   │   ├── commands.py        # Command handling
│   │   ├── tts.py             # Text-to-Speech functionality
│   │   ├── recognizer.py      # Voice recognition
│   │   ├── startup.py         # Startup configuration
│   │   └── utils.py           # Utility functions
│   ├── services               # External services
│   │   ├── time_service.py    # Time-related functions
│   │   └── system_info.py     # System information retrieval
│   ├── notes                  # Note management
│   │   ├── __init__.py
│   │   └── store.py           # Note storage and retrieval
│   └── config                 # Configuration settings
│       └── settings.py
├── tests                      # Unit tests
│   ├── test_memory.py
│   ├── test_commands.py
│   └── test_tts.py
├── scripts                    # Utility scripts
│   ├── install_autostart.sh   # Script for autostart setup
│   ├── setup_service.sh       # Service installation script
│   └── run_local.sh          # Local run script
├── system                     # System-specific configurations
│   └── linux
│       └── echo.service       # Systemd service configuration
├── docs                       # Documentation
│   └── architecture.md        # Project architecture documentation
├── .gitignore                 # Git ignore file
├── requirements.txt           # Project dependencies
├── pyproject.toml            # Project configuration
├── README.md                  # Project documentation
└── LICENSE                    # Licensing information
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd echo-assistant
   ```
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Set up the service for automatic startup (Linux):
   ```
   ./scripts/install_autostart.sh
   ```

## Usage
To run the Echo Assistant locally for testing and development:
```
./scripts/run_local.sh
```

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.