
from src.database.sql_validator import execute_read_only

query = """
SELECT complaint_type
FROM service_requests
LIMIT 5
"""

try:
    results = execute_read_only(query)

    print("Read-only SQL execution successful!")
    print("\nResults:")

    for row in results:
        print(row)

except (ValueError, Exception) as error:
    print("Execution failed:", error)
