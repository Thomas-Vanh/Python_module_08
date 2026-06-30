import sys
import importlib
import types

print("LOADING STATUS: Loading programs...")
print("Checking dependencies:")

required_packages: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "requests": "Network access ready",
    "matplotlib": "Visualization ready"
}

missing_packages: list[str] = []
installed_modules: dict[str, tuple[str, str]] = {}
for module_name, description in required_packages.items():
    try:
        mod: types.ModuleType = importlib.import_module(module_name)
        version: str = str(getattr(mod, "__version__", "unknown"))
        installed_modules[module_name] = (version, description)
    except ImportError:
        missing_packages.append(module_name)

if missing_packages:
    for pkg in required_packages:
        if pkg in missing_packages:
            print(f"[MISSING] {pkg} - Not available")
        else:
            mod_missing: types.ModuleType = importlib.import_module(pkg)
            ver_missing: str = str(getattr(mod_missing, "__version__", "unk"))
            print(f"[OK] {pkg} ({ver_missing})")
    print("\n Error: Missing dependencies detected.")
    print("--------------------------------------------------")
    print("To install with pip:")
    print("   pip install -r requirements.txt")
    print("\nTo install with Poetry:")
    print("   poetry install")
    print("--------------------------------------------------")
    sys.exit(1)

for pkg, (ver, desc) in installed_modules.items():
    print(f"[OK] {pkg} ({ver}) - {desc}")

import pandas as pd  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

print("Analyzing Matrix data...")
print("Processing 1000 data points...")

try:
    rng: np.random.Generator = np.random.default_rng(seed=42)
    timestamps: np.ndarray = np.arange(1000)
    sentinel_stream: np.ndarray = rng.normal(loc=50, scale=15, size=1000)
    agent_pings: np.ndarray = rng.poisson(lam=5, size=1000)
    df: pd.DataFrame = pd.DataFrame({
        "Tick": timestamps,
        "Sentinel_Load": sentinel_stream,
        "Agent_Pings": agent_pings
    })
except Exception as e:
    print(f"Critical Error during data stream processing: {e}")
    print("Data recovery fallback initiated. Exiting safely.")
    sys.exit(1)

print("Generating visualization...")
try:
    fig: plt.Figure = plt.figure(figsize=(10, 5))
    plt.plot(
        df["Tick"][:200],
        df["Sentinel_Load"][:200],
        color="#FF9100",
        label="Sentinel System Load"
    )
    plt.title("Matrix Data Stream Analysis")
    plt.xlabel("Timeline Ticks")
    plt.ylabel("Load Matrix %")
    plt.grid(True, alpha=0.3)
    plt.legend()

    output_file: str = "matrix_analysis.png"
    plt.savefig(output_file)
    plt.close()
except Exception as e:
    print(f"Error during visualization generation: {e}")
    sys.exit(1)
print("Analysis complete!")
print(f"Results saved to: {output_file}")
