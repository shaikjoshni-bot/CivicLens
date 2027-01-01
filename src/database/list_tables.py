
import sqlite3

DB_PATH = "data/curated/civiclens.db"

connection = sqlite3.connect(
    f"file:{DB_PATH}?mode=ro",
    uri=True
)

try:
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type = ?",
        ("table",)
    )

    tables = cursor.fetchall()

    print("Database tables:")

    for table in tables:
        print("-", table[0])

finally:
    connection.close()
