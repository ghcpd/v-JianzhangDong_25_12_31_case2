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
