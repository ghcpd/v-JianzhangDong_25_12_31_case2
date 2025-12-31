@echo off
setlocal

echo [CI] Checking Python version...
python --version || goto fail

echo [CI] Installing dependencies...
pip install -r requirements.txt || goto fail

echo [CI] Import check...
python -c "import app.main" || goto fail

echo [CI] Configuration validation...
set APP_MODE=dev
python -c "from app.config import validate_config; validate_config()" || goto fail

echo CI passed.
exit /b 0

:fail
echo CI failed.
exit /b 1
