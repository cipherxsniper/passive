import sqlite3
import os

DB = "omega_v3/learning/data.db"

def init_db():
    os.makedirs("omega_v3/learning", exist_ok=True)

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        title TEXT,
        predicted_score REAL,
        actual_views INTEGER DEFAULT 0,
        watch_time REAL DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

    print("🧠 Learning DB initialized")
