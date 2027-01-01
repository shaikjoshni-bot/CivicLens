import sqlite3

DB_PATH = "data/curated/civiclens.db"


def inspect_schema():

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    print("DATABASE TABLES")

    for (table_name,) in tables:

        print(f"\nTable: {table_name}")

        cursor.execute(
            f'PRAGMA table_info("{table_name}")'
        )

        columns = cursor.fetchall()

        for column in columns:
            print(
                f"Column: {column[1]} | "
                f"Type: {column[2]}"
            )

    connection.close()


if __name__ == "__main__":
    inspect_schema()