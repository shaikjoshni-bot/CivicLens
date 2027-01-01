import sqlite3

db_path = "data/curated/civiclens.db"

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Query 1: Total requests
cursor.execute("""
    SELECT COUNT(*)
    FROM service_requests
""")

print("Total Requests:", cursor.fetchone()[0])

# Query 2: Top 10 complaint types
cursor.execute("""
    SELECT complaint_type, COUNT(*) AS total
    FROM service_requests
    WHERE complaint_type IS NOT NULL
    GROUP BY complaint_type
    ORDER BY total DESC
    LIMIT 10
""")

print("\nTop 10 Complaint Types:")

for row in cursor.fetchall():
    print(row)

# Query 3: Borough-wise requests
cursor.execute("""
    SELECT borough, COUNT(*) AS total
    FROM service_requests
    WHERE borough IS NOT NULL
    GROUP BY borough
    ORDER BY total DESC
""")

print("\nBorough-wise Requests:")

for row in cursor.fetchall():
    print(row)

connection.close()