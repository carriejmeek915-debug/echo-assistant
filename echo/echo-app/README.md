# Echo Application

## Overview
The Echo application is a versatile voice assistant designed to provide users with various functionalities, including memory management, command execution, and offline text-to-speech capabilities. It can respond to simple commands such as retrieving the current time, providing system information, and managing notes.

## Features
- **Memory Management**: Store and retrieve notes and other data.
- **Simple Commands**: Execute commands like:
  - **Time**: Get the current time.
  - **System Info**: Retrieve system information.
  - **Notes**: Create, view, and delete notes.
- **Automatic Startup**: The application can be configured to start automatically on system boot across different operating systems (Linux, macOS, Windows).
- **Offline Text-to-Speech**: Convert text to speech without requiring an internet connection.

## Project Structure
```
echo-app
├── src
│   ├── main.py
│   ├── echo
│   │   ├── __init__.py
│   │   ├── core.py
│   │   ├── cli.py
│   │   ├── config.py
│   │   ├── memory
│   │   │   ├── __init__.py
│   │   │   ├── store.py
│   │   │   └── persistence.py
│   │   ├── commands
│   │   │   ├── __init__.py
│   │   │   ├── time_cmd.py
│   │   │   ├── sysinfo_cmd.py
│   │   │   └── notes_cmd.py
│   │   ├── tts
│   │   │   ├── __init__.py
│   │   │   ├── offline_tts.py
│   │   │   └── voices.py
│   │   ├── audio
│   │   │   └── recorder.py
│   │   └── utils
│   │       ├── __init__.py
│   │       └── helpers.py
├── tests
│   ├── test_memory.py
│   ├── test_commands.py
│   └── test_tts.py
├── scripts
│   ├── install_autostart.sh
│   ├── systemd
│   │   └── echo.service
│   ├── macos
│   │   └── com.example.echo.plist
│   └── windows
│       └── schedule_task.ps1
├── configs
│   └── default.yaml
├── data
│   └── notes.db
├── pyproject.toml
├── requirements.txt
├── setup.cfg
├── .gitignore
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd echo-app
   ```
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the Echo application, execute the following command:
```
python src/main.py
```

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.