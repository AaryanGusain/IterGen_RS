#!/bin/bash

# Setup script for FOL Research with IterGen

echo "Setting up FOL Research environment..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Clone IterGen if not present
if [ ! -d "itergen" ]; then
    echo "Cloning IterGen repository..."
    git clone https://github.com/structuredllm/itergen.git
else
    echo "IterGen already cloned. Updating..."
    cd itergen
    git pull
    cd ..
fi

# Create .env file from example if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please edit .env file with your specific settings."
fi

echo "Setup complete!"
echo "To activate the environment, run: source venv/bin/activate"
echo "To run the FOL generator, run: python simple_itergen_fol.py"
