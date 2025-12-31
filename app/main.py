import sys
from pathlib import Path

# When the module is executed directly as a script (python app/main.py), Python
# sets sys.path[0] to the script directory (app/). To ensure absolute imports
# like `from app.config import ...` continue to work, add the project root to
# sys.path when __package__ is None.
if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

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
