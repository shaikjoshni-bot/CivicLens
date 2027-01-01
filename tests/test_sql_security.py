import pytest
from src.database.sql_validator import execute_read_only
from src.database.sql_validator import validate_sql


def test_select_query_allowed():
    query = "SELECT complaint_type FROM service_requests LIMIT 5"
    valid, message = validate_sql(query)

    assert valid is True


def test_delete_query_blocked():
    query = "DELETE FROM service_requests"
    valid, message = validate_sql(query)

    assert valid is False


def test_unknown_table_blocked():
    query = "SELECT * FROM unknown_table LIMIT 5"
    valid, message = validate_sql(query)

    assert valid is False


def test_missing_limit_blocked():
    query = "SELECT * FROM service_requests"
    valid, message = validate_sql(query)

    assert valid is False


def test_large_limit_blocked():
    query = "SELECT * FROM service_requests LIMIT 5000"
    valid, message = validate_sql(query)

    assert valid is False
def test_multiple_statements_blocked():
    query = (
        "SELECT complaint_type FROM service_requests LIMIT 5;"
        "DELETE FROM service_requests"
    )

    valid, message = validate_sql(query)

    assert valid is False


def test_unsafe_function_blocked():
    query = "SELECT random() FROM service_requests LIMIT 1"

    with pytest.raises(Exception):
        execute_read_only(query)