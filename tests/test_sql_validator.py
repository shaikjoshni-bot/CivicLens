
import pytest

from src.database.sql_validator import validate_sql


@pytest.mark.parametrize(
    "query, expected",
    [
        # Allowed query
        ("SELECT complaint_type FROM service_requests LIMIT 5", True),

        # Allowed query with trailing semicolon
        ("SELECT * FROM service_requests LIMIT 10;", True),

        # Block modification commands
        ("DELETE FROM service_requests", False),

        # Block unknown tables
        ("SELECT * FROM unknown_table LIMIT 5", False),

        # Require LIMIT
        ("SELECT * FROM service_requests", False),

        # Block excessive row limits
        ("SELECT * FROM service_requests LIMIT 1001", False),

        # Block multiple statements
        (
            "SELECT * FROM service_requests LIMIT 5; "
            "DELETE FROM service_requests",
            False,
        ),

        # Block SQL comments
        ("SELECT * FROM service_requests -- comment LIMIT 5", False),

        # Block empty queries
        ("", False),
    ],
)
def test_validate_sql(query, expected):
    valid, message = validate_sql(query)

    assert valid is expected, (
        f"Unexpected validation result for: {query}\n"
        f"Validator message: {message}"
    )
