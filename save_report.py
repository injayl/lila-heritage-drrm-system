import sqlite3
from datetime import datetime

def save_report(site_id, user_id, report_text):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    date_now = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute("""
        INSERT INTO reports (site_id, user_id, report_text, status, date_submitted)
        VALUES (?, ?, ?, 'Pending', ?)
    """, (site_id, user_id, report_text, date_now))

    conn.commit()
    conn.close()