from src.database.sql_validator import (
    validate_sql,
    execute_read_only
)


def run_sql_query(sql_query):

    # Step 1: Validate SQL
    valid, message = validate_sql(sql_query)

    if not valid:
        return {
            "success": False,
            "message": message,
            "sql": sql_query,
            "results": []
        }

    # Step 2: Execute SQL safely
    try:
        results = execute_read_only(sql_query)

        return {
            "success": True,
            "message": "Query executed successfully.",
            "sql": sql_query,
            "results": results
        }

    except Exception as error:
        return {
            "success": False,
            "message": str(error),
            "sql": sql_query,
            "results": []
        }