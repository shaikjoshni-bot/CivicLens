import pandas as pd
from pathlib import Path

csv_path = Path("data/processed/311_service_requests_cleaned.csv")
output_path = Path("docs/data_dictionary/data_dictionary.md")

df = pd.read_csv(csv_path, nrows=1)

descriptions = {
    "unique_key": "Unique identifier for the service request.",
    "created_date": "Date and time when the request was created.",
    "closed_date": "Date and time when the request was closed.",
    "agency": "Agency responsible for the request.",
    "agency_name": "Full name of the responsible agency.",
    "complaint_type": "Category of the reported complaint.",
    "descriptor": "Additional description of the complaint.",
    "status": "Current status of the service request.",
    "borough": "NYC borough associated with the request.",
    "incident_zip": "ZIP code associated with the incident.",
    "latitude": "Latitude coordinate of the incident.",
    "longitude": "Longitude coordinate of the incident."
}

lines = [
    "# CivicLens - Data Dictionary",
    "",
    "## Dataset Information",
    "",
    "- Dataset: NYC 311 Service Requests",
    "- Source: NYC Open Data",
    "- Sample size: 10,000 records in the original extract",
    "- File: data/processed/311_service_requests_cleaned.csv",
    "",
    "## Column Definitions",
    "",
    "| Column Name | Data Type | Description |",
    "|---|---|---|"
]

for column in df.columns:
    dtype = str(df[column].dtype)
    description = descriptions.get(
        column,
        "Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition."
    )
    lines.append(f"| {column} | {dtype} | {description} |")

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("Data dictionary created:", output_path)
print("Columns documented:", len(df.columns))
