import sqlite3
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# DELETE ALL DATA
cursor.execute("DELETE FROM sites")

# RESET AUTO-INCREMENT ID
cursor.execute("DELETE FROM sqlite_sequence WHERE name='sites'")

conn.commit()

# VERIFY IMMEDIATELY
cursor.execute("SELECT COUNT(*) FROM sites")
print("AFTER DELETE:", cursor.fetchone())

conn.close()

print("Sites removed successfully.")