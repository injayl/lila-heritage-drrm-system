import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# ✅ FIX ALL IMAGE FILENAMES BASED ON YOUR ACTUAL FILES

cursor.execute("""
UPDATE sites SET image = "Nazareno Shrine.png"
WHERE name = "Nazareno Shrine"
""")

cursor.execute("""
UPDATE sites SET image = "Blessed Trinity Hill.png"
WHERE name = "Blessed Trinity Hill"
""")

cursor.execute("""
UPDATE sites SET image = "Tinugdan Spring.webp"
WHERE name = "Tinugdan Spring"
""")

cursor.execute("""
UPDATE sites SET image = "Holy Rosary Parish.jpg"
WHERE name = "Holy Rosary Parish"
""")

cursor.execute("""
UPDATE sites SET image = "Carmelite Monastery.png"
WHERE name = "Carmelite Monastery"
""")

cursor.execute("""
UPDATE sites SET image = "Kawa Falls.png"
WHERE name = "Kawa Falls"
""")

cursor.execute("""
UPDATE sites SET image = "Lila Municipal Hall.png"
WHERE name = "Lila Municipal Hall"
""")

cursor.execute("""
UPDATE sites SET image = "Lila Public Market.jpg"
WHERE name = "Lila Public Market"
""")

cursor.execute("""
UPDATE sites SET image = "Lomanoy Beach.avif"
WHERE name = "Lomanoy Beach"
""")

cursor.execute("""
UPDATE sites SET image = "St. Michael the Archangel Exorcism Center.png"
WHERE name = "St. Michael the Archangel Exorcism Center"
""")

cursor.execute("""
UPDATE sites SET image = "Tiguis Falls.png"
WHERE name = "Tiguis Falls"
""")

conn.commit()
conn.close()

print("✅ ALL IMAGES FIXED SUCCESSFULLY!")