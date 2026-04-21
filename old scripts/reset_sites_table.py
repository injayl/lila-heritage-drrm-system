import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Delete the entire sites table
cursor.execute("DROP TABLE IF EXISTS sites")

# Recreate the table
cursor.execute("""
CREATE TABLE sites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT,
    latitude REAL,
    longitude REAL,
    image TEXT,
    risk_level TEXT
)
""")

conn.commit()
conn.close()

print("Sites table reset successfully.")