import importlib

def check(module):
    try:
        importlib.import_module(module)
        print("✔ OK:", module)
    except Exception as e:
        print("❌ FAIL:", module, e)
