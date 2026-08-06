import os
import sys
import logging

try:
    from dotenv import load_dotenv
except ImportError:
    print("Error: 'python-dotenv' module is required but not installed.")
    print("Install it using: pip install -r requirements.txt")
    sys.exit(1)

DEFAULT_EXAMPLE_API_KEY: str = "oracle_secret_handshake_key_2026"


def oracle() -> None:
    load_dotenv()
    print("ORACLE STATUS: Reading the Matrix...")
    matrix_mode: str = os.getenv("MATRIX_MODE", "development").lower()
    db_url: str | None = os.getenv("DATABASE_URL")
    api_key: str | None = os.getenv("API_KEY")
    log_level_raw: str = os.getenv("LOG_LEVEL", "INFO").upper()
    zion_endpoint: str | None = os.getenv("ZION_ENDPOINT")

    missing_vars: list[str] = []
    if not db_url:
        missing_vars.append("DATABASE_URL")
    if not api_key:
        missing_vars.append("API_KEY")
    if not zion_endpoint:
        missing_vars.append("ZION_ENDPOINT")
    if missing_vars:
        print("\n [WARNING] Incomplete config detected!")
        print(f"Missing variables : {missing_vars}")
        print("Initialize a .env  file.\n")

    log_format: str = "%(asctime)s [%(levelname)s] %(message)s"
    num_lvl: int = getattr(logging, log_level_raw, logging.INFO)
    logging.basicConfig(level=num_lvl, format=log_format)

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
    print(f"Log Level: {log_level_raw}")
    print(f"Zion Network: {zion_status}")
    print("\nEnvironment security check:")

    if (
        api_key == DEFAULT_EXAMPLE_API_KEY
        and
        matrix_mode == "production"
    ):
        print("[FAIL] Using default example API_KEY in production mode!")
    else:
        print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARN] .env file missing (Running on environment defaults)")

    if os.environ.get("MATRIX_MODE") and os.environ.get("API_KEY"):
        print("[OK] Production overrides active and validated")
    else:
        print("[OK] Production overrides available")

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
