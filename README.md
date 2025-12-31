# CI/CD Project Overview

This project includes a simple Python application with CI/CD pipelines.

## Generated Files and Their Purpose

- **.venv/**: Virtual environment directory containing isolated Python dependencies for the project.
- **.gitignore**: File to exclude the .venv directory and other unwanted files from version control.
- **logs/test_run.log**: Log file containing the output from running the CI and CD pipelines.
- **report.json**: JSON report documenting all identified and fixed CI/CD issues.
- **requirements.txt**: Updated with pinned, stable, and secure dependency versions.
- **ci/ci_pipeline.bat**: Modified CI pipeline script with environment variable setup.
- **cd/cd_pipeline.bat**: Modified CD pipeline script with corrected execution command and environment setup.

## How to Check Logs

To view the test results, open the file `logs/test_run.log`. This file contains the complete output from both the CI and CD pipeline executions, including any errors or success messages.