@echo off
setlocal

echo [CD] Version check...
python -c "from app.main import check_version; check_version()" || goto fail

echo [CD] Runtime execution...
python app/main.py || goto fail

echo CD passed.
exit /b 0

:fail
echo CD failed.
exit /b 1
