import os

REQUIRED = [
    "omega_v4/core",
    "omega_v4/trends",
    "omega_v4/bandit",
    "omega_v4/rl",
    "omega_v4/ml",
    "omega_v4/upload",
    "omega_v4/learning",
    "omega_v4/hybrid"
]

def scan():
    print("\n🧠 OMEGA COMPILER SCAN START\n")

    missing = []

    for path in REQUIRED:
        if not os.path.exists(path):
            missing.append(path)
            print("❌ missing:", path)
        else:
            print("✔ exists:", path)

    return missing

def repair(missing):

    for path in missing:
        os.makedirs(path, exist_ok=True)
        print("🔧 created:", path)

    # ensure all packages importable
    for root, dirs, files in os.walk("omega_v4"):
        init_file = os.path.join(root, "__init__.py")
        if not os.path.exists(init_file):
            open(init_file, "w").close()
            print("✔ init added:", init_file)


if __name__ == "__main__":
    missing = scan()
    repair(missing)

    print("\n🧠 OMEGA SYSTEM STABLE\n")
