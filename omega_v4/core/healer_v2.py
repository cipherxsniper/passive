import os
import sys
import importlib
import traceback


OMEGA_ROOTS = [
    "omega_v4",
    "omega_v5"
]


def ensure_structure():

    for root in OMEGA_ROOTS:

        for path in [
            f"{root}/core",
            f"{root}/video",
            f"{root}/upload",
            f"{root}/intelligence",
            f"{root}/rl",
            f"{root}/ml",
            f"{root}/data"
        ]:

            os.makedirs(path, exist_ok=True)

            init_file = f"{path}/__init__.py"

            if not os.path.exists(init_file):
                open(init_file, "w").close()

    print("🛠 Omega structure verified")


def safe_import(module_path):

    try:
        return importlib.import_module(module_path)

    except Exception as e:

        print("⚠ import failure:", module_path)
        print(traceback.format_exc())

        heal_missing_module(module_path)

        return importlib.import_module(module_path)


def heal_missing_module(module_path):

    parts = module_path.split(".")

    if len(parts) < 2:
        return

    base = parts[0]

    path = base + "/" + "/".join(parts[1:-1])

    os.makedirs(path, exist_ok=True)

    file_path = base + "/" + "/".join(parts[1:]) + ".py"

    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            f.write("# auto-healed omega module\n")

    print("🧬 healed module:", file_path)


def auto_heal_runtime():

    try:
        ensure_structure()

    except Exception as e:

        print("🔥 critical heal triggered")
        print(e)
