import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# USERS

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
email TEXT,
password TEXT,
role TEXT
)
""")

# HERITAGE SITES

cursor.execute("""
CREATE TABLE IF NOT EXISTS sites(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
description TEXT,
latitude REAL,
longitude REAL,
image TEXT,
risk_level TEXT
)
""")

# REPORTS

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(
id INTEGER PRIMARY KEY AUTOINCREMENT,
site_id INTEGER,
user_id INTEGER,
report_text TEXT,
status TEXT,
date_submitted TEXT,
FOREIGN KEY(site_id) REFERENCES sites(id),
FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

# HAZARDS

cursor.execute("""
CREATE TABLE IF NOT EXISTS hazards(
id INTEGER PRIMARY KEY AUTOINCREMENT,
site_id INTEGER,
hazard_type TEXT,
description TEXT,
FOREIGN KEY(site_id) REFERENCES sites(id)
)
""")

conn.commit()
conn.close()

print("Database tables created.")