import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

updates = [

("Holy Rosary Parish",
"""The Our Lady of the Holy Rosary Parish in Lila, Bohol, established in 1869 (later re-established 1925), is a Roman Catholic church in the Diocese of Tagbilaran. Located in the town center, it is a concrete American-period structure known for interior ceiling paintings by Ray Francia and its role as a spiritual center for the community."""),

("Lila Municipal Hall",
"""The Lila Municipal Hall serves as the seat of government for the municipality of Lila in Bohol. It manages the town’s 18 barangays and oversees public services and local governance for the coastal municipality."""),

("Lila Public Market",
"""The Lila Public Market is the central commercial hub of the municipality where agricultural products, seafood, and everyday goods are traded. It supports the local economy and serves as a meeting place for community commerce."""),

("Lomanoy Beach",
"""Lomanoy Beach is a quiet coastal destination in Lila known for its clear turquoise waters and relaxing atmosphere. Located near the national highway, it offers affordable cottages and promotes a clean-as-you-go policy."""),

("Tiguis Falls",
"""Tiguis Falls in Brgy. Tiguis, Lila, Bohol is a scenic waterfall known for its refreshing swimming waters and natural surroundings. It offers simple recreational facilities such as cottages and rope swings."""),

("Carmelite Monastery",
"""The Carmelite Monastery in Lila is a contemplative religious community established in May 2009 under the Diocese of Tagbilaran. It provides a quiet environment for prayer, reflection, and spiritual retreat."""),

("St. Michael the Archangel Exorcism Center",
"""The St. Michael the Archangel Exorcism Center in Malinao East, Lila, Bohol is a specialized Catholic ministry center dedicated to spiritual healing and counseling. It opened in July 2025 under the Diocese of Tagbilaran."""),

("Kawa Falls",
"""Kawa Falls in Brgy. Cogon, Lila, Bohol is a hidden natural attraction known for its cold refreshing waters and peaceful natural environment. It is accessed through rural paths and is popular among visitors seeking a quiet nature experience.""")

]

for name, description in updates:
    cursor.execute(
        "UPDATE sites SET description=? WHERE name=?",
        (description, name)
    )

conn.commit()
conn.close()

print("Site descriptions updated successfully.")