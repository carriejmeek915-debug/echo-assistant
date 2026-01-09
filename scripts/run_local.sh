#!/bin/bash

# Navigate to the project directory
cd "$(dirname "$0")/../.."

# Activate the virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run the echo assistant
python src/echo.py