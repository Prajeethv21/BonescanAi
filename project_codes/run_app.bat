@echo off
echo ================================================
echo    BoneScan AI - Bone Tumor Detection System
echo ================================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)
echo.

echo Checking required packages...
pip list | findstr "flask torch torchvision opencv-python pillow numpy reportlab" > nul
if errorlevel 1 (
    echo Some packages are missing. Installing required packages...
    pip install flask torch torchvision opencv-python pillow numpy pandas openpyxl reportlab scikit-learn
    echo.
)

echo Checking model file...
if not exist "densenet_best.pt" (
    echo WARNING: Model file 'densenet_best.pt' not found!
    echo Please ensure the trained model is in the current directory.
    pause
    exit /b 1
)
echo.

echo Checking data directory...
if not exist "C:\Users\praje\Documents\Majorproject\prepared_dataset" (
    echo WARNING: Dataset directory not found!
    echo The application may not load class names correctly.
    echo.
)

echo Creating required directories...
if not exist "static\uploads" mkdir static\uploads
if not exist "static\reports" mkdir static\reports
if not exist "static\results" mkdir static\results
if not exist "history" mkdir history
echo.

echo ================================================
echo Starting BoneScan AI Application...
echo ================================================
echo.
echo Access the application at:
echo   Homepage:    http://localhost:5000/
echo   Dashboard:   http://localhost:5000/dashboard
echo   History:     http://localhost:5000/history
echo   Compare:     http://localhost:5000/compare
echo.
echo Press Ctrl+C to stop the server
echo ================================================
echo.

python app_flask.py
