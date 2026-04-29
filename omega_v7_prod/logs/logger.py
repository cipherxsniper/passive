import json
import os
from datetime import datetime

LOG_FILE = "omega_v7_prod/logs/system.log"

def log(event, data=None):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    entry = {
        "time": str(datetime.now()),
        "event": event,
        "data": data
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

    print("🪵", event)
