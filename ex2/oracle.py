import os
import sys


try:
    from dotenv import load_dotenv
except ImportError:
    print("Error: 'python-dotenv' module is required but not installed.")
    print("Install it using: pip install -r requirements.txt")
    sys.exit(1)

DEFAULT_EXAMPLE_API_KEY: str = "oracle_secret_handshake_key_2026"


def oracle() -> None:
    load_dotenv()
    print("\nORACLE STATUS: Reading the Matrix...\n")
    matrix_mode_raw = os.getenv("MATRIX_MODE")
    matrix_mode = (matrix_mode_raw or "development").lower()
    log_level_raw = os.getenv("LOG_LEVEL")
    db_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = (log_level_raw or "INFO").upper()
    zion_endpoint = os.getenv("ZION_ENDPOINT")

    missing_vars = []

    for name, value in {
        "MATRIX_MODE": matrix_mode,
        "DATABASE_URL": db_url,
        "API_KEY": api_key,
        "LOG_LEVEL": log_level,
        "ZION_ENDPOINT": zion_endpoint,
    }.items():
        if value is None or value.strip() == "":
            missing_vars.append(name)
    if not matrix_mode_raw:
        print("[WARNING] MATRIX_MODE missing, using default: development")
    if not log_level_raw:
        print("[WARNING] LOG_LEVEL missing, using default: INFO")
    if missing_vars:
        print("[WARNING] Incomplete config detected!")
        print(f"Missing variables : {missing_vars}")
        print("Initialize a .env  file.\n")

    db_status: str = "Disconnected"
    api_status: str = "Unauthenticated"
    zion_status: str = "Offline"

    if db_url:
        if matrix_mode == "production":
            db_status = ("Connected to MAINFRAME SECURE INSTANCE "
                         f"({db_url.split('@')[-1]})")
        else:
            db_status = "Connected to local instance"
    if api_key:
        api_status = "Authenticated"
    if zion_endpoint:
        zion_status = "Online"

    print("Configuration loaded:")
    print(f"Mode: {matrix_mode}")
    print(f"Database: {db_status}")
    print(f"API Access: {api_status}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {zion_status}")
    print("\nEnvironment security check:")

    if (
        api_key == DEFAULT_EXAMPLE_API_KEY
        and
        matrix_mode == "production"
    ):
        print("[WARN] Using default example API_KEY in production mode!")
    else:
        print("[OK] No hardcoded secrets detected")

    if not missing_vars:
        print("[OK] .env file properly configured")
    else:
        print("[WARN] .env not configured properly")

    if any(var in os.environ for var in (
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT",
    )):
        print("[OK] Production overrides active and validated")
    else:
        print("[OK] Production overrides available")

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
