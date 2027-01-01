import time
import re
import sqlite3

DB_PATH = "data/curated/civiclens.db"

APPROVED_TABLES = {
    "service_requests",
    "borough_summary",
    "complaint_summary"
}
MAX_ROWS = 1000
SAFE_FUNCTIONS = {
    "count", "sum", "avg", "min", "max",
    "lower", "upper", "length", "substr",
    "trim", "round", "coalesce", "ifnull",
    "abs", "date", "strftime", "julianday"
}

BLOCKED_KEYWORDS = {
    "INSERT", "UPDATE", "DELETE", "DROP",
    "ALTER", "CREATE", "REPLACE", "ATTACH",
    "DETACH", "PRAGMA", "VACUUM"
}


def validate_sql(query):

    if not query or not query.strip():
        return False, "SQL query is empty."

    sql = query.strip()

    # Only allow one SELECT statement.
    if not re.match(r"^SELECT\b", sql, re.IGNORECASE):
        return False, "Only SELECT queries are allowed."

    # Remove one optional trailing semicolon.
    sql = sql.rstrip(";").strip()

    if ";" in sql:
        return False, "Multiple SQL statements are not allowed."

    # Reject SQL comments.
    if "--" in sql or "/*" in sql or "*/" in sql:
        return False, "SQL comments are not allowed."

    # Reject database modification keywords.
    words = set(re.findall(r"\b[A-Za-z_]+\b", sql.upper()))

    if words.intersection(BLOCKED_KEYWORDS):
        return False, "Database modification commands are blocked."

    # Require an explicit LIMIT.
    limit_match = re.search(
        r"\bLIMIT\s+(\d+)\s*$",
        sql,
        re.IGNORECASE
    )

    if not limit_match:
        return False, "A LIMIT clause is required."

    if int(limit_match.group(1)) > MAX_ROWS:
        return False, "Maximum allowed LIMIT is 1000."

    # Check table references.
    table_matches = re.findall(
        r"\b(?:FROM|JOIN)\s+([A-Za-z_][A-Za-z0-9_]*)",
        sql,
        re.IGNORECASE
    )

    if not table_matches:
        return False, "No approved table was found."

    for table in table_matches:
        if table.lower() not in APPROVED_TABLES:
            return False, f"Table '{table}' is not approved."

    return True, "SQL passed basic validation."


def execute_read_only(query):
    valid, message = validate_sql(query)

    if not valid:
        raise ValueError(message)

    connection = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )

    deadline = time.monotonic() + 5

    def authorizer(action, arg1, arg2, database, trigger):

        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK

        if action == sqlite3.SQLITE_READ:
            if arg1 in APPROVED_TABLES:
                return sqlite3.SQLITE_OK
            return sqlite3.SQLITE_DENY

        if action == sqlite3.SQLITE_FUNCTION:
            function_name = (arg2 or arg1 or "").lower()

            if function_name in SAFE_FUNCTIONS:
                return sqlite3.SQLITE_OK

            return sqlite3.SQLITE_DENY

        return sqlite3.SQLITE_DENY

    def timeout_check():
        return 1 if time.monotonic() > deadline else 0

    try:
        connection.set_authorizer(authorizer)
        connection.set_progress_handler(timeout_check, 1000)

        cursor = connection.cursor()
        cursor.execute(query)

        return cursor.fetchall()

    finally:
        connection.close()

if __name__ == "__main__":

    test_queries = [
        "SELECT complaint_type FROM service_requests LIMIT 5",
        "DELETE FROM service_requests",
        "SELECT * FROM unknown_table LIMIT 5",
        "SELECT * FROM service_requests"
    ]

    for query in test_queries:

        valid, message = validate_sql(query)

        print("\nQuery:", query)
        print("Valid:", valid)
        print("Message:", message)