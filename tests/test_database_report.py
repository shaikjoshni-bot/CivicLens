
import json
from pathlib import Path

from src.database.database_report import generate_report


def test_database_report_generation():
    generate_report()

    report_path = Path("reports/database_report.json")

    assert report_path.exists()

    report = json.loads(
        report_path.read_text(encoding="utf-8")
    )

    assert report["total_requests"] == 10000
    assert len(report["borough_summary"]) == 6
    assert len(report["top_10_complaints"]) == 10

    assert (
        report["top_10_complaints"][0]["complaint_type"]
        == "Illegal Parking"
    )
