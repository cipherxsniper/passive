import os

TARGET_FILES = [
    "omega_core/omega_core.py",
]

OLD_IMPORT = "from omega_v4.video.build_video_fix import build_video"
NEW_IMPORT = "from omega_v4.video.build_video_final import build_video"

def update_file(path):
    if not os.path.exists(path):
        print(f"⚠️ File not found: {path}")
        return

    with open(path, "r") as f:
        content = f.read()

    if OLD_IMPORT not in content:
        print(f"⚠️ Import not found in {path}")
        return

    content = content.replace(OLD_IMPORT, NEW_IMPORT)

    with open(path, "w") as f:
        f.write(content)

    print(f"✅ Updated: {path}")

if __name__ == "__main__":
    for file in TARGET_FILES:
        update_file(file)
