#!/bin/bash

# Activate virtual environment
if [ -d "venv" ]; then
  echo "Activating virtual environment..."
  source venv/bin/activate
  # Keep the shell interactive to reflect the (venv) prompt
  exec bash --rcfile <(echo "source venv/bin/activate; exec bash")
else
  echo "Virtual environment not found. Please create one using 'python3 -m venv venv' and install dependencies."
  exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
  echo ".env file not found. Please create it and add your API keys."
  exit 1
fi

# Install dependencies
if [ -f "requirements.txt" ]; then
  echo "Installing dependencies..."
  pip install -r requirements.txt
else
  echo "requirements.txt not found. Please ensure it exists in the project root."
  exit 1
fi

# Provide instructions for running scripts
echo "\nSetup complete. You can now run any script using the following command:"
echo "python3 <path_to_script>.py"
echo "\nExample:"
echo "python3 1-fundamentals/1-hello-world.py"