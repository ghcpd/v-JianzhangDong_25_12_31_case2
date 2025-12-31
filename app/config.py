import os

def validate_config():
    mode = os.environ.get("APP_MODE")
    if mode not in ("dev", "prod"):
        raise RuntimeError("Invalid APP_MODE")
