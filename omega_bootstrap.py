import os

STRUCTURE = [
    "omega_v4/core",
    "omega_v4/trends",
    "omega_v4/bandit",
    "omega_v4/rl",
    "omega_v4/ml",
    "omega_v4/upload",
    "omega_v4/learning",
    "omega_v4/hybrid",
]

def ensure_structure():
    for path in STRUCTURE:
        os.makedirs(path, exist_ok=True)
        print("✔ ensured:", path)

if __name__ == "__main__":
    ensure_structure()
