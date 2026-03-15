import sys
import importlib

def check_setup():
    print(f"+++ Checking Poetry environment +++");

    # 1. Check Python version
    print(f"[1] Python version: {sys.version.split()[0]}......OK")

    # 2. Check the list of required libraries
    packages = [
        "stonesoup",
        "numpy",
        "scipy",
        "matplotlib",
    ]

    for pkg in packages:
        try:
            mod = importlib.import_module(pkg)
            version = getattr(mod, "__version__","unknown")
            print(f"[+] {pkg} (v{version})......OK")
        except ImportError:
            print(f"[X] {pkg} - hasn't found! Run 'poetry install'")
            return

    # 3. Basic test of Stone Soup (simple filter creation)
    try:
        from stonesoup.models.transition.linear import ConstantVelocity
        from stonesoup.types.state import GaussianState
        from datetime import timedelta
        
        model = ConstantVelocity(noise_diff_coeff=0.1)
        state = GaussianState([[0], [1]], [[1, 0], [0, 1]])
        _ = model.function(state, noise=True, time_interval=timedelta(seconds=1))
        print("[2] Математическое ядро Stone Soup...OK")
    except Exception as e:
        print(f"[X] Ошибка при тесте Stone Soup: {e}")
        return

    print("\nVerify poetry install configuration...OK");
    
if __name__ == "__main__":
    check_setup()
