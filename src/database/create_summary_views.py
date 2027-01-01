
import sqlite3

DB_PATH = "data/curated/civiclens.db"

def create_views():
    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE VIEW IF NOT EXISTS borough_summary AS
            SELECT
                borough,
                COUNT(*) AS total_requests
            FROM service_requests
            GROUP BY borough
        """)

        cursor.execute("""
            CREATE VIEW IF NOT EXISTS complaint_summary AS
            SELECT
                complaint_type,
                COUNT(*) AS total_requests
            FROM service_requests
            GROUP BY complaint_type
        """)

        connection.commit()

        print("Summary views created successfully!")

        for view in ["borough_summary", "complaint_summary"]:
            cursor.execute(
                f"SELECT COUNT(*) FROM {view}"
            )
            print(f"{view}: {cursor.fetchone()[0]} rows")

    finally:
        connection.close()


if __name__ == "__main__":
    create_views()
