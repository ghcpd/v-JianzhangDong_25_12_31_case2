# make imports work when executed as `python app/main.py` or as a module
try:
    from app.config import validate_config
except Exception:
    import os, sys
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from app.config import validate_config

def check_version():
    with open("version.txt", "r") as f:
        content = f.read().strip()
    if not content.startswith("v") or "." not in content:
        raise RuntimeError("Invalid version format")

def main():
    validate_config()
    print("Application started")

if __name__ == "__main__":
    main()
