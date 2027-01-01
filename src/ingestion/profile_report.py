import pandas as pd
import json
from pathlib import Path

# Load raw dataset
df = pd.read_csv("data/raw/311_service_requests.csv")

# Create profiling report
report = {
    "dataset_name": "NYC 311 Service Requests",
    "total_rows": int(df.shape[0]),
    "total_columns": int(df.shape[1]),
    "column_names": df.columns.tolist(),
    "data_types": df.dtypes.astype(str).to_dict(),
    "missing_values": df.isnull().sum().to_dict(),
    "duplicate_unique_keys": int(df["unique_key"].duplicated().sum()),
    "top_complaint_types": df["complaint_type"].value_counts().head(10).to_dict(),
    "borough_distribution": df["borough"].value_counts().to_dict(),
    "status_distribution": df["status"].value_counts().to_dict()
}

# Create reports folder
output_path = Path("reports/data_profiling_report.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

# Save report
with open(output_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4, default=str)

print("Profiling report created successfully!")
print("Saved to:", output_path)