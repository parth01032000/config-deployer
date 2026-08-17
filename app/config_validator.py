import yaml
import sys

REQUIRED_KEYS = ["environment", "log_level", "max_connections"]
VALID_LOG_LEVELS = ["debug", "info", "warning", "error"]

def validate_config(config_path):
    with open(config_path) as f:
        config = yaml.safe_load(f)

    errors = []
    for key in REQUIRED_KEYS:
        if key not in config:
            errors.append(f"Missing required key: {key}")

    if config.get("log_level") not in VALID_LOG_LEVELS:
        errors.append(f"Invalid log_level: {config.get('log_level')}")

    if config.get("max_connections", 0) <= 0:
        errors.append("max_connections must be positive")

    if errors:
        print(f"Validation FAILED for {config_path}:")
        for e in errors:
            print(f"  - {e}")
        return False

    print(f"Validation PASSED for {config_path}")
    return True

if __name__ == "__main__":
    config_path = sys.argv[1] if len(sys.argv) > 1 else "configs/dev/app-config.yaml"
    valid = validate_config(config_path)
    sys.exit(0 if valid else 1)
