@echo off
echo Installing Python packages...
echo.

REM Try different Python commands
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Using 'python -m pip'...
    python -m pip install -r requirements.txt
    goto :end
)

py --version >nul 2>&1
if %errorlevel% == 0 (
    echo Using 'py -m pip'...
    py -m pip install -r requirements.txt
    goto :end
)

pip --version >nul 2>&1
if %errorlevel% == 0 (
    echo Using 'pip' directly...
    pip install -r requirements.txt
    goto :end
)

echo ERROR: Python or pip not found!
echo Please install Python from https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation.
pause
exit /b 1

:end
echo.
echo Installation complete!
pause

