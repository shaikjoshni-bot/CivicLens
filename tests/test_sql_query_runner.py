from src.database.sql_query_runner import run_sql_query


def test_valid_query():
    query = """
    SELECT complaint_type
    FROM service_requests
    LIMIT 5
    """

    result = run_sql_query(query)

    assert result["success"] is True
    assert len(result["results"]) <= 5


def test_unsafe_query():
    query = "DELETE FROM service_requests"

    result = run_sql_query(query)

    assert result["success"] is False
    assert result["results"] == []