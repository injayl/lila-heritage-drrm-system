import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Nazarino Shrine
cursor.execute("""
UPDATE sites SET 
description = "The Nazareno Shrine in Lila, Bohol, frequently referred to as the Bud Black Nazarene Chapel or White Nazarene Shrine, is a prominent pilgrimage site located in Purok 7, Barangay San Agustin. It is a mountain shrine dedicated to the Black Nazarene, known for its miraculous reputation and as a center of devotion during the annual Feast of the Black Nazarene in January.",
image = "Nazareno Shrine.png"
WHERE name = "Nazareno Shrine"
""")

# Blessed Trinity Hill
cursor.execute("""
UPDATE sites SET 
description = "Blessed Trinity Hill is a scenic site located in the municipality of Lila, Bohol. It is primarily known as a peaceful destination for spiritual reflection and religious observation, particularly during the Lenten season.",
image = "Blessed Trinity Hill.png"
WHERE name = "Blessed Trinity Hill"
""")

# Tinugdan Spring
cursor.execute("""
UPDATE sites SET 
description = "Tinugdan Spring is a natural cold spring located in Poblacion, Lila, Bohol, known for its refreshing, crystal-clear waters and peaceful atmosphere. Often described as a hidden gem, it offers a more raw and less commercialized experience compared to other tourist spots in Bohol.",
image = "Tinugdan Spring.webp"
WHERE name = "Tinugdan Spring"
""")

conn.commit()
conn.close()

print("✅ Sites updated successfully!")