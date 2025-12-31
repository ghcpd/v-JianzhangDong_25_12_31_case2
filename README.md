# CI/CD fixes and generated files

## Overview
This repository had CI/CD issues that were identified and fixed; new/supporting files were added to make CI/CD reproducible locally.

### Files added/modified
- `requirements.txt` — cleaned (no runtime third-party deps). Pip install is now a no-op for runtime requirements.
- `.gitignore` — ensures `.venv/` and `logs/` are not committed.
- `.venv/` — created locally (excluded from Git).
- `logs/test_run.log` — CI/CD run output (created when you run the pipelines).
- `report.json` — machine-readable report of CI/CD problems found and fixes applied.

## How to reproduce locally
1. Create and activate the virtual environment:
   - Windows (PowerShell): `python -m venv .venv; .\.venv\Scripts\Activate.ps1`
2. Install dependencies:
   - `python -m pip install --upgrade pip setuptools wheel`
   - `python -m pip install -r requirements.txt`
3. Run CI/CD pipelines (the commands used by the automated fix):
   - `powershell -Command "$env:APP_MODE='dev'; .\\ci\\ci_pipeline.bat 2>&1 | Tee-Object -FilePath logs\\test_run.log -Append"
   - `powershell -Command "$env:APP_MODE='dev'; .\\cd\\cd_pipeline.bat 2>&1 | Tee-Object -FilePath logs\\test_run.log -Append"`

## Where to find logs
- The combined CI/CD run output is at `logs/test_run.log`.
