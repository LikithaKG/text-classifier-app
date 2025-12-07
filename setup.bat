@echo off
echo [*] Installing dependencies...

REM Install Flask and Transformers using python -m pip to ensure correct version
python -m pip install --no-cache-dir flask==3.0.3 transformers==4.45.2
if ERRORLEVEL 1 (
    echo Error: Failed to install Flask or Transformers.
    exit /b 1
)

REM Set PyTorch CPU-only index
set "PIP_INDEX_URL=https://download.pytorch.org/whl/cpu"
python -m pip install --no-cache-dir torch==2.5.1 --index-url %PIP_INDEX_URL%
if ERRORLEVEL 1 (
    echo Error: Failed to install PyTorch (CPU-only).
    exit /b 1
)

echo [✓] All dependencies installed successfully (CPU-only build).
exit /b 0
