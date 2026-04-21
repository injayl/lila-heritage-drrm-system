import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

admins = [

("admin", "admin1@lila.gov.ph", "admin123", "admin"),
("admin", "admin2@lila.gov.ph", "admin123", "admin"),
("admin", "admin3@lila.gov.ph", "admin123", "admin")

]

cursor.executemany(
"INSERT INTO users (username,email,password,role) VALUES (?,?,?,?)",
admins
)

conn.commit()
conn.close()

print("Admins created successfully.")