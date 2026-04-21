import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

hazards = [

# Holy Rosary Parish
(1, "Flood Risk", "Possible flooding during heavy rain"),
(1, "Strong Winds", "Typhoon winds may damage structures"),

# Carmelite Monastery
(3, "Landslide Risk", "Hill terrain prone to soil movement"),
(3, "Flood Risk", "Heavy rainfall may cause water accumulation"),

# Tiguis Falls
(4, "Flash Flood", "Sudden increase of water during heavy rain"),
(4, "Rockfall Risk", "Loose rocks near waterfall"),

# Lomanoy Beach
(6, "Storm Surge", "Coastal flooding during strong typhoons"),
(6, "Coastal Erosion", "Sea level and waves may erode shoreline"),

# Tinugdan Falls
(7, "Flash Flood", "Water level rises rapidly during storms"),

# Nazareno Shrine
(8, "Structural Damage", "Old structure may weaken over time"),

# Blessed Trinity Hill
(9, "Landslide Risk", "Steep terrain susceptible to landslides"),

# Lila Public Market
(10, "Flood Risk", "Drainage overflow during heavy rain"),

# Lapyahan sa Bonkokan Ubos
(11, "Storm Surge", "Coastal exposure during typhoons"),
(11, "Strong Winds", "Open coastal area vulnerable to typhoon winds"),

# Lila Municipal Hall
(12, "Storm Surge", "Municipal building near coastal zone"),
(12, "Coastal Flooding", "Possible sea water intrusion"),
(12, "Strong Winds", "Typhoon winds may affect infrastructure")

]

cursor.executemany(
"INSERT INTO hazards (site_id, hazard_type, description) VALUES (?, ?, ?)",
hazards
)

conn.commit()
conn.close()

print("Hazards seeded successfully.")