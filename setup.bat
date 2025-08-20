@echo off
REM Setup script for FOL Research with IterGen (Windows)

echo Setting up FOL Research environment...

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Clone IterGen if not present
if not exist "itergen" (
    echo Cloning IterGen repository...
    git clone https://github.com/structuredllm/itergen.git
) else (
    echo IterGen already cloned. Updating...
    cd itergen
    git pull
    cd ..
)

REM Create .env file from example if it doesn't exist
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo Please edit .env file with your specific settings.
)

echo Setup complete!
echo To activate the environment, run: venv\Scripts\activate
echo To run the FOL generator, run: python simple_itergen_fol.py
pause
