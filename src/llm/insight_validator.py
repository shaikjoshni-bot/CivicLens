
import re


def extract_numbers(text):
    """Extract numeric values from generated insight text."""
    matches = re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?", text)

    numbers = set()

    for value in matches:
        try:
            numbers.add(float(value.replace(",", "")))
        except ValueError:
            continue

    return numbers


def collect_report_numbers(data):
    """Collect numeric values from the analytics report."""
    numbers = set()

    if isinstance(data, dict):
        for value in data.values():
            numbers.update(collect_report_numbers(value))

    elif isinstance(data, list):
        for value in data:
            numbers.update(collect_report_numbers(value))

    elif isinstance(data, (int, float)) and not isinstance(data, bool):
        numbers.add(float(data))

    elif isinstance(data, str):
        # Include year and month values such as 2026-12.
        if re.fullmatch(r"\d{4}-\d{2}", data):
            year, month = data.split("-")
            numbers.add(float(year))
            numbers.add(float(month))

    return numbers


def validate_insight_numbers(insight, analytics_report):
    """Check whether numeric claims appear in the source report."""
    if not isinstance(insight, str) or not insight.strip():
        return {
            "valid": False,
            "unsupported_numbers": [],
            "message": "Insight text is empty or invalid."
        }

    generated_numbers = extract_numbers(insight)
    report_numbers = collect_report_numbers(analytics_report)

    unsupported = sorted(generated_numbers - report_numbers)

    return {
        "valid": len(unsupported) == 0,
        "unsupported_numbers": unsupported,
        "message": (
            "All numeric values were found in the report."
            if not unsupported
            else "Some numeric values were not found in the report."
        )
    }
