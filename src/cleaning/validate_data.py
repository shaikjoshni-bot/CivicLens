import pandas as pd
from pathlib import Path
import json

# Load cleaned dataset
file_path = Path("data/processed/311_service_requests_cleaned.csv")
df = pd.read_csv(file_path)

# Validation checks
report = {
    "total_rows": int(len(df)),
    "total_columns": int(len(df.columns)),
    "duplicate_unique_keys": int(df["unique_key"].duplicated().sum()),
    "missing_unique_keys": int(df["unique_key"].isna().sum()),
    "missing_created_dates": int(df["created_date"].isna().sum()),
    "missing_complaint_types": int(df["complaint_type"].isna().sum()),
    "missing_boroughs": int(df["borough"].isna().sum()),
    "required_columns_present": all(
        col in df.columns
        for col in ["unique_key", "created_date", "complaint_type", "borough", "status"]
    ),
    "file_exists": file_path.exists()
}

# Convert date for validation
created_dates = pd.to_datetime(df["created_date"], errors="coerce")
report["invalid_created_dates"] = int(created_dates.isna().sum())

# Save validation report
output_path = Path("reports/data_validation_report.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("========== DATA VALIDATION ==========")

for key, value in report.items():
    print(f"{key}: {value}")

print("\nValidation report saved:", output_path)