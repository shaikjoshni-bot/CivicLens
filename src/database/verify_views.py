import sqlite3

DB_PATH = "data/curated/civiclens.db"

connection = sqlite3.connect(
    f"file:{DB_PATH}?mode=ro",
    uri=True
)

cursor = connection.cursor()

cursor.execute("""
    SELECT name, type
    FROM sqlite_master
    WHERE type IN ('table', 'view')
    ORDER BY type, name
""")

for name, object_type in cursor.fetchall():
    print(f"{object_type}: {name}")

connection.close()