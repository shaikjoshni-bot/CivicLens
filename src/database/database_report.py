import sqlite3
import json
from pathlib import Path

DB_PATH = "data/curated/civiclens.db"
OUTPUT_PATH = Path("reports/database_report.json")


def generate_report():
    connection = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )

    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM service_requests
    """)
    total_requests = cursor.fetchone()[0]

    cursor.execute("""
        SELECT borough, total_requests
        FROM borough_summary
        ORDER BY total_requests DESC
    """)
    boroughs = cursor.fetchall()

    cursor.execute("""
        SELECT complaint_type, total_requests
        FROM complaint_summary
        ORDER BY total_requests DESC
        LIMIT 10
    """)
    top_complaints = cursor.fetchall()

    connection.close()

    report = {
        "total_requests": total_requests,
        "borough_summary": [
            {"borough": name, "total_requests": count}
            for name, count in boroughs
        ],
        "top_10_complaints": [
            {"complaint_type": name, "total_requests": count}
            for name, count in top_complaints
        ]
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("Database report generated successfully!")
    print(f"Saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    generate_report()