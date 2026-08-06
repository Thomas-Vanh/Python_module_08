#!/usr/bin/env python3
import sys
import importlib
import types

REQUIRED_PACKAGES: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "requests": "Network access ready",
    "matplotlib": "Visualization ready",
}

PIP_SPECS: dict[str, str] = {
    "pandas": ">=2.0.0",
    "numpy": ">=1.24.0",
    "requests": ">=2.31.0",
    "matplotlib": ">=3.7.0",
}

POETRY_SPECS: dict[str, str] = {
    "pandas": "^2.0.0",
    "numpy": "^1.24.0",
    "requests": "^2.31.0",
    "matplotlib": "^3.7.0",
}


def check_dependencies() -> tuple[dict[str, tuple[str, str]], list[str]]:
    installed: dict[str, tuple[str, str]] = {}
    missing: list[str] = []
    for module_name, description in REQUIRED_PACKAGES.items():
        try:
            mod: types.ModuleType = importlib.import_module(module_name)
            version: str = str(getattr(mod, "__version__", "unknown"))
            installed[module_name] = (version, description)
        except ImportError:
            missing.append(module_name)
    return installed, missing


def print_dependency_report(
    installed: dict[str, tuple[str, str]], missing: list[str]
) -> None:
    for pkg in REQUIRED_PACKAGES:
        if pkg in missing:
            print(f"[MISSING] {pkg} - Not available")
        else:
            version, description = installed[pkg]
            print(f"[OK] {pkg} ({version}) - {description}")


def print_installation_instructions() -> None:
    print("\n Error: Missing dependencies detected.")
    print("--------------------------------------------------")
    print("To install with pip:")
    print("   pip install -r requirements.txt")
    print("\nTo install with Poetry:")
    print("   poetry install")
    print("--------------------------------------------------")


def compare_package_managers(installed: dict[str, tuple[str, str]]) -> None:
    print("\nDependency manager comparison:")
    print(
        f"{'Package':<12}{'Installed':<12}"
        f"{'pip (requirements.txt)':<26}{'poetry (pyproject.toml)':<26}"
    )
    for pkg, (version, _desc) in installed.items():
        print(
            f"{pkg:<12}{version:<12}"
            f"{PIP_SPECS[pkg]:<26}{POETRY_SPECS[pkg]:<26}"
        )
    print(
        "\npip installs exactly what requirements.txt lists, with no "
        "lockfile by default. Poetry resolves the full dependency graph "
        "from pyproject.toml and freezes it in poetry.lock, so every "
        "install is reproducible."
    )


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")

    installed, missing = check_dependencies()
    print_dependency_report(installed, missing)

    if missing:
        print_installation_instructions()
        sys.exit(1)

    compare_package_managers(installed)

    import pandas as pd  # noqa: E402
    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.figure import Figure
    import numpy.typing as npt

    print("\nAnalyzing Matrix data...")
    print("Processing 1000 data points...")

    try:
        rng: np.random.Generator = np.random.default_rng(seed=42)
        timestamps: npt.NDArray[np.int64] = np.arange(1000)
        sentinel_stream: npt.NDArray[np.float64] = rng.normal(loc=50,
                                                              scale=15,
                                                              size=1000)
        agent_pings: npt.NDArray[np.int64] = rng.poisson(lam=5, size=1000)
        df: pd.DataFrame = pd.DataFrame({
            "Tick": timestamps,
            "Sentinel_Load": sentinel_stream,
            "Agent_Pings": agent_pings,
        })
    except Exception as e:
        print(f"Critical Error during data stream processing: {e}")
        print("Data recovery fallback initiated. Exiting safely.")
        sys.exit(1)

    print("Generating visualization...")
    try:
        fig: Figure = plt.figure(figsize=(10, 5))
        plt.plot(
            df["Tick"][:200],
            df["Sentinel_Load"][:200],
            color="#FF9100",
            label="Sentinel System Load",
        )
        plt.title("Matrix Data Stream Analysis")
        plt.xlabel("Timeline Ticks")
        plt.ylabel("Load Matrix %")
        plt.grid(True, alpha=0.3)
        plt.legend()

        output_file: str = "matrix_analysis.png"
        plt.savefig(output_file)
        plt.close(fig)
    except Exception as e:
        print(f"Error during visualization generation: {e}")
        sys.exit(1)

    print("Analysis complete!")
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    main()
