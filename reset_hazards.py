import sqlite3
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# delete all hazards
cursor.execute("DELETE FROM hazards")

conn.commit()
conn.close()

print("Hazards table cleared.")