import pandas as pd
import sqlite3
from pathlib import Path

# File paths
csv_path = Path("data/processed/311_service_requests_cleaned.csv")
db_path = Path("data/curated/civiclens.db")

# Create database directory
db_path.parent.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(csv_path)

print("Dataset loaded:", df.shape)

# Connect to SQLite database
connection = sqlite3.connect(db_path)

try:
    # Store records in SQLite
    df.to_sql(
        "service_requests",
        connection,
        if_exists="replace",
        index=False
    )

    # Create an index for frequently queried columns
    connection.execute(
        "CREATE INDEX idx_complaint_type "
        "ON service_requests(complaint_type)"
    )

    connection.execute(
        "CREATE INDEX idx_borough "
        "ON service_requests(borough)"
    )

    connection.commit()

    # Verify database records
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM service_requests")
    total_records = cursor.fetchone()[0]

    print("\nDatabase created successfully!")
    print("Database location:", db_path)
    print("Records stored:", total_records)

finally:
    connection.close()