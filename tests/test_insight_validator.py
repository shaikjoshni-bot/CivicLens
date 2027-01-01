
from src.llm.insight_validator import validate_insight_numbers


def test_valid_numbers():
    report = {
        "basic_metrics": {
            "total_requests": 10000
        },
        "top_complaints": [
            {
                "complaint_type": "Illegal Parking",
                "request_count": 1431
            }
        ]
    }

    insight = (
        "There were 10000 requests. "
        "Illegal Parking received 1431 requests."
    )

    result = validate_insight_numbers(insight, report)

    assert result["valid"] is True
    assert result["unsupported_numbers"] == []


def test_unsupported_numbers():
    report = {
        "basic_metrics": {
            "total_requests": 10000
        }
    }

    insight = "There were 9999 requests."

    result = validate_insight_numbers(insight, report)

    assert result["valid"] is False
    assert 9999.0 in result["unsupported_numbers"]


def test_empty_insight():
    report = {"basic_metrics": {"total_requests": 10000}}

    result = validate_insight_numbers("", report)

    assert result["valid"] is False
