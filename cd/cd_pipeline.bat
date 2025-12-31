@echo off
setlocal

set APP_MODE=dev

echo [CD] Version check...
python -c "from app.main import check_version; check_version()" || goto fail

echo [CD] Runtime execution...
python -m app.main || goto fail

echo CD passed.
exit /b 0

:fail
echo CD failed.
exit /b 1
