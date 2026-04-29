import sqlite3

DB = "omega_v3/learning/data.db"

def update_result(title, views, watch_time):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        UPDATE predictions
        SET actual_views = ?, watch_time = ?
        WHERE title = ?
    """, (views, watch_time, title))

    conn.commit()
    conn.close()
