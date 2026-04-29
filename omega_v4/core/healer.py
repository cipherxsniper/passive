import os
import importlib

REQUIRED_DIRS = [
    "omega_v4/core",
    "omega_v4/trends",
    "omega_v4/bandit",
    "omega_v4/rl",
    "omega_v4/ml",
    "omega_v4/upload",
    "omega_v4/learning",
    "omega_v4/hybrid",
    "omega_v4/data"
]

def heal_structure():
    print("\n🛠 SELF-HEAL CHECK START")

    for d in REQUIRED_DIRS:
        os.makedirs(d, exist_ok=True)
        init_file = os.path.join(d, "__init__.py")

        if not os.path.exists(init_file):
            open(init_file, "w").close()

    print("✔ structure healed")


def safe_import(module):
    try:
        return importlib.import_module(module)
    except Exception as e:
        print("❌ import failed:", module)
        print("🛠 attempting heal...")

        heal_structure()

        try:
            return importlib.import_module(module)
        except Exception as e2:
            print("🔥 still failing:", module, e2)
            return None
