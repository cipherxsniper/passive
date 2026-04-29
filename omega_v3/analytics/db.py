import sqlite3

DB = "omega_v3/analytics/data.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS performance (
        video_id TEXT,
        title TEXT,
        views INTEGER,
        watch_time REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def log_video(video_id, title, views=0, watch_time=0):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        INSERT INTO performance (video_id, title, views, watch_time)
        VALUES (?, ?, ?, ?)
    """, (video_id, title, views, watch_time))

    conn.commit()
    conn.close()
