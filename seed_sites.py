import sqlite3
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

sites = [

("Holy Rosary Parish", "The Our Lady of the Holy Rosary Parish in Lila, Bohol, established in 1869 (later re-established 1925), is a Roman Catholic church in the Diocese of Tagbilaran. Located in the town center, it is a concrete American-period structure known for interior ceiling paintings by Ray Francia and its role as a spiritual center for the community.", 9.59151027015964, 124.09568342350505, "Holy Rosary Parish.jpg", "Medium"),
("St. Michael the Archangel Exorcism Center", "The St. Michael the Archangel Exorcism Center is a religious facility under the Diocese of Tagbilaran, located in Brgy. Malinao East, Lila, Bohol. It is situated specifically at the back of the Carmelite Monastery. The center was formally blessed and commissioned on July 31, 2025, in a ceremony led by Most Rev. Alberto S. Uy (Abet Uy) and diocesan exorcists. It serves as a specialized ministry center for spiritual healing, deliverance, and addressing extraordinary spiritual disturbances.", 9.601798710754304, 124.1255, "St. Michael the Archangel Exorcism Center.png", "Low"),
("Carmelite Monastery", "The Carmelite Monastery in Lila is a contemplative religious community established in May 2009 under the Diocese of Tagbilaran. It provides a quiet environment for prayer, reflection, and spiritual retreat.", 9.601415543745107, 124.12454893212217, "Carmelite Monastery.png", "Low"),
("Tiguis Falls", "Tiguis Falls in Brgy. Tiguis, Lila, Bohol is a scenic waterfall known for its refreshing swimming waters and natural surroundings. The place became known because the falls are just near the sea.", 9.590977904952839, 124.07779993416985, "Tiguis Falls.png", "Medium"),
("Kawa Falls", "Kawa Falls in Brgy. Cogon, Lila, Bohol is a hidden natural attraction known for its cold refreshing waters and peaceful natural environment. It is accessed through rural paths and is popular among visitors seeking a quiet nature experience.", 9.607212056538234, 124.11070547116361, "Kawa Falls.png", "Medium"),
("Lomanoy Beach", "Lomanoy Beach is a quiet coastal destination in Lila known for its clear turquoise waters and relaxing atmosphere. t offers affordable cottages and promotes a clean-as-you-go policy.", 9.591302022146301, 124.08124044848037, "Lomanoy Beach.avif", "Medium"),
("Tinugdan Spring", "Tinugdan Spring is a natural cold spring located in Poblacion, Lila, Bohol, known for its refreshing and peaceful atmosphere. The place offers a more raw and less commercialized experience.", 9.593009997361776, 124.09221100524306, "Tinugdan Spring.webp", "Low"),
("Nazareno Shrine", "The Nazareno Shrine in Lila, Bohol, frequently referred to as the Bud Black Nazarene Chapel, is a prominent pilgrimage site located in Barangay Malinao West. It is a mountain shrine dedicated to the Black Nazarene, known for its miraculous reputation and as a center of devotion.", 9.617276547665874, 124.11133730642526, "Nazareno Shrine.png", "Medium"),
("Blessed Trinity Hill", "Blessed Trinity Hill is a scenic site located in the municipality of Lila, Bohol. It is primarily known as a peaceful destination for spiritual reflection and religious observation, particularly during the Lenten season.", 9.601549744025915, 124.07142468637085, "Blessed Trinity Hill.png", "Low"),
("Lila Public Market", "The Lila Public Market is the central commercial hub of the municipality where agricultural products, seafood, and everyday goods are traded. It supports the local economy and serves as a meeting place for community commerce.", 9.591670269958676, 124.09352580400052, "Lila Public Market.jpg", "Low"),
("Lila Municipal Hall", "The Lila Municipal Hall serves as the seat of government for the municipality of Lila in Bohol. It manages the town’s 18 barangays and oversees public services and local governance for the coastal municipality.", 9.590261846860153, 124.09561301195328, "Lila Municipal Hall.png", "Low")

]

cursor.executemany(
"INSERT INTO sites (name, description, latitude, longitude, image, risk_level) VALUES (?, ?, ?, ?, ?, ?)",
sites
)

conn.commit()
conn.close()

print("Sites restored successfully.")