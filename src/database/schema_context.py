import sqlite3

DB_PATH = "data/curated/civiclens.db"

APPROVED_TABLES = ["service_requests"]


def get_schema_context():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    schema = {}

    for table in APPROVED_TABLES:

        cursor.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type = 'table' AND name = ?",
            (table,)
        )

        if cursor.fetchone() is None:
            raise ValueError(
                f"Approved table '{table}' does not exist."
            )

        cursor.execute(
            f'PRAGMA table_info("{table}")'
        )

        columns = cursor.fetchall()

        schema[table] = [
            {
                "column": column[1],
                "type": column[2]
            }
            for column in columns
        ]

    connection.close()

    return schema


if __name__ == "__main__":

    database_schema = get_schema_context()

    print("APPROVED DATABASE SCHEMA")

    for table, columns in database_schema.items():

        print(f"\nTable: {table}")

        for column in columns:
            print(
                f"{column['column']} "
                f"({column['type']})"
            )