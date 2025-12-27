#!/bin/bash
# Install requirements script for Linux/Mac

echo "Installing Python packages..."
echo

# Check if python3 exists
if command -v python3 &> /dev/null; then
    echo "Using 'python3 -m pip'..."
    python3 -m pip install -r requirements.txt
elif command -v python &> /dev/null; then
    echo "Using 'python -m pip'..."
    python -m pip install -r requirements.txt
elif command -v pip3 &> /dev/null; then
    echo "Using 'pip3'..."
    pip3 install -r requirements.txt
elif command -v pip &> /dev/null; then
    echo "Using 'pip'..."
    pip install -r requirements.txt
else
    echo "ERROR: Python or pip not found!"
    echo "Please install Python from https://www.python.org/downloads/"
    exit 1
fi

echo
echo "Installation complete!"

