#!/usr/bin/env python3
import sys
import os
import site


def main() -> None:
    print("MATRIX STATUS:", end=" ")
    if hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix:
        print("Welcome to the construct\n")
        print(f"Current Python: {sys.executable}")
        venv: str = os.path.basename(sys.prefix)
        print(f"Virtual Environment: {venv}")
        print(f"Environment Path: {sys.prefix}\n")
        print("SUCCESS: You're in an isolated environment! "
              "Safe to install packages without affecting the global system."
              "\n")
        print(f"Package installation path:\n{site.getsitepackages()[0]}")
    else:
        print("You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment! "
              "The machines can see everything you install.\n")
        print(
            "To enter the construct, run:\n"
            "python -m venv matrix_env\n"
            "source matrix_env/bin/activate # On Unix\n"
            "matrix_env\\Scripts\\activate # On Windows\n"
              )
        print("Then run this program again.")


if __name__ == "__main__":
    main()
