@echo off
REM Quick Deployment Script for Windows
echo.
echo ======================================================================
echo AI MODEL BENCHMARKING SUITE - QUICK DEPLOY
echo ======================================================================
echo.
echo Choose deployment method:
echo.
echo [1] Install Locally (Recommended for development)
echo [2] Create ZIP Archive (For sharing with team)
echo [3] Build Distributable Package (For pip installation)
echo [4] Show Deployment Status
echo [0] Exit
echo.
set /p choice="Enter choice (0-4): "

if "%choice%"=="1" goto install_local
if "%choice%"=="2" goto create_zip
if "%choice%"=="3" goto build_package
if "%choice%"=="4" goto show_status
if "%choice%"=="0" goto end
echo Invalid choice
pause
exit /b

:install_local
echo.
echo Installing package locally in editable mode...
pip install -e .
if %errorlevel%==0 (
    echo.
    echo [SUCCESS] Package installed!
    echo.
    echo You can now run:
    echo   ai-benchmark --help
    echo   ai-benchmark --quick
    echo   ai-benchmark-dashboard
) else (
    echo [FAIL] Installation failed. Check errors above.
)
pause
exit /b

:create_zip
echo.
echo Creating ZIP archive for distribution...
echo.
powershell -Command "Compress-Archive -Path * -DestinationPath ai-benchmark-suite-v1.0.0.zip -Force -CompressionLevel Optimal"
if %errorlevel%==0 (
    echo.
    echo [SUCCESS] Archive created: ai-benchmark-suite-v1.0.0.zip
    echo.
    echo Share this file via:
    echo   - Email
    echo   - Cloud storage (OneDrive, Google Drive)
    echo   - Internal file server
) else (
    echo [FAIL] Archive creation failed
)
pause
exit /b

:build_package
echo.
echo Building distributable package...
echo.
python setup.py sdist bdist_wheel
if %errorlevel%==0 (
    echo.
    echo [SUCCESS] Package built successfully!
    echo.
    echo Files created in dist/ folder
    echo.
    echo To install:
    echo   pip install dist\ai_benchmark_suite-1.0.0-py3-none-any.whl
) else (
    echo [FAIL] Build failed
)
pause
exit /b

:show_status
echo.
echo ======================================================================
echo DEPLOYMENT STATUS
echo ======================================================================
echo.
pip show ai-benchmark-suite >nul 2>&1
if %errorlevel%==0 (
    echo [OK] Package installed via pip
) else (
    echo [--] Package not installed
)

if exist "dist\" (
    echo [OK] Distribution files exist in dist/
) else (
    echo [--] No distribution files
)

if exist ".git\" (
    echo [OK] Git repository initialized
) else (
    echo [--] Git not initialized
)

if exist "ai-benchmark-suite-v1.0.0.zip" (
    echo [OK] ZIP archive exists
) else (
    echo [--] No ZIP archive
)

echo.
echo See DEPLOYMENT.md for full deployment guide
echo.
pause
exit /b

:end
echo.
echo Exiting deployment tool.
exit /b 0
