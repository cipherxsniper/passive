import sys
import time

def progress_bar(label, duration=5):
    steps = 30

    for i in range(steps + 1):
        percent = int((i / steps) * 100)
        bar = "█" * i + "-" * (steps - i)

        sys.stdout.write(f"\r📤 {label} [{bar}] {percent}%")
        sys.stdout.flush()

        time.sleep(duration / steps)

    print("\n✅ Upload complete")
