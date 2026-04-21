import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# ✅ FIX NAME: Tinugdan Falls → Tinugdan Spring
cursor.execute("""
UPDATE sites
SET name = "Tinugdan Spring"
WHERE name = "Tinugdan Falls"
""")

# ✅ FIX NAME: Nazarino → Nazareno
cursor.execute("""
UPDATE sites
SET name = "Nazareno Shrine"
WHERE name = "Nazarino Shrine"
""")

# ✅ UPDATE NAZARENO SHRINE INFO + IMAGE
cursor.execute("""
UPDATE sites SET 
description = "The Nazareno Shrine in Lila, Bohol is a mountain pilgrimage site dedicated to the Black Nazarene. It is known for its miraculous reputation and is visited especially during January festivities.",
image = "Nazarino Shrine.png"
WHERE name = "Nazareno Shrine"
""")

# ✅ UPDATE BLESSED TRINITY HILL
cursor.execute("""
UPDATE sites SET 
description = "Blessed Trinity Hill is a peaceful spiritual destination in Lila, Bohol, ideal for prayer and reflection especially during Lenten season.",
image = "Blessed Trinity Hill.png"
WHERE name = "Blessed Trinity Hill"
""")

# ✅ UPDATE TINUGDAN SPRING
cursor.execute("""
UPDATE sites SET 
description = "Tinugdan Spring is a natural cold spring in Lila, Bohol with crystal-clear waters and a calm environment, perfect for relaxation.",
image = "Tinugdan Spring.webp"
WHERE name = "Tinugdan Spring"
""")

conn.commit()
conn.close()

print("✅ ALL FIXED CLEANLY!")