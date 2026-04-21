import sqlite3
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# CLEAR OLD DATA
cursor.execute("DELETE FROM hazards")

def get_id(name):
    cursor.execute("SELECT id FROM sites WHERE name=?", (name,))
    result = cursor.fetchone()
    return result[0] if result else None

hazards = [

# Holy Rosary Parish
(get_id("Holy Rosary Parish"), "Flood Risk", "Possible flooding during heavy rain"),
(get_id("Holy Rosary Parish"), "Strong Winds", "Typhoon winds may damage structures"),
(get_id("Holy Rosary Parish"), "Structural Risk", "The site may have weakened structural integrity, especially during large gatherings or natural hazards."),

# St. Michael
(get_id("St. Michael the Archangel Exorcism Center"), "Structural Risk", "The site may have weakened structural integrity, especially during large gatherings or natural hazards."),

# Carmelite Monastery
(get_id("Carmelite Monastery"), "Structural Risk", "The site may have weakened structural integrity, especially during large gatherings or natural hazards."),

# Tiguis Falls
(get_id("Tiguis Falls"), "Storm Surge", "Coastal flooding during typhoons"),

# Kawa Falls
(get_id("Kawa Falls"), "Flash Flood", "Water level rises rapidly"),
(get_id("Kawa Falls"), "Slippery Rocks", "Wet surfaces may cause accidents"),

# Lomanoy Beach
(get_id("Lomanoy Beach"), "Storm Surge", "Coastal flooding during typhoons"),

# Tinugdan Spring
(get_id("Tinugdan Spring"), "Flash Flood", "Water level rises rapidly"),

# Nazareno Shrine
(get_id("Nazareno Shrine"), "Landslide Risk", "Hill terrain prone to soil movement"),

# Blessed Trinity Hill
(get_id("Blessed Trinity Hill"), "Landslide Risk", "Steep terrain"),

# Lila Public Market
(get_id("Lila Public Market"), "Strong Winds", "Typhoon winds may damage structures"),
(get_id("Lila Public Market"), "Fire Risk", "Dense commercial area"),

# Lila Municipal Hall
(get_id("Lila Municipal Hall"), "Strong Winds", "Typhoon winds may damage structures"),
(get_id("Lila Municipal Hall"), "Storm Surge", "Coastal flooding during typhoons"),
(get_id("Lila Municipal Hall"), "Flood Risk", "Possible drainage overflow")

]

# REMOVE NONE VALUES (VERY IMPORTANT)
hazards = [h for h in hazards if h[0] is not None]

cursor.executemany(
    "INSERT INTO hazards (site_id, hazard_type, description) VALUES (?, ?, ?)",
    hazards
)

conn.commit()
conn.close()

print("HAZARDS FINAL FIX DONE")