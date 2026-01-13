#!/bin/bash

# Update pip
pip install --upgrade pip

# Install dependencies from requirements.txt
if [ -f requirements.txt ]; then
    pip install -r requirements.txt
else
    echo "requirements.txt not found!"
    exit 1
fi

echo "Initialization complete."
