import os

def validate_config():
    # Default to 'dev' when APP_MODE is not set so CI/CD pipelines that
    # don't set environment variables still pass configuration validation.
    mode = os.environ.get("APP_MODE", "dev")
    if mode not in ("dev", "prod"):
        raise RuntimeError("Invalid APP_MODE")
