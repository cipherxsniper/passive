import time

def retry(fn, attempts=3, delay=3):
    for i in range(attempts):
        try:
            return fn()
        except Exception as e:
            print(f"⚠️ Attempt {i+1} failed:", e)
            time.sleep(delay)

    raise Exception("❌ All retry attempts failed")
