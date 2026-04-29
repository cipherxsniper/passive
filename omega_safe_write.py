import os

def write(path, content):

    # auto-create missing folders
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)

    with open(path, "w") as f:
        f.write(content)

    print("✔ written safely:", path)
