import pandas as pd
from pathlib import Path
import json

# Load cleaned dataset
df = pd.read_csv("data/processed/311_service_requests_cleaned.csv")

print("Dataset loaded:", df.shape)

# Convert date column
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

# 1. Total service requests
total_requests = len(df)

# 2. Complaint types
complaint_types = (
    df["complaint_type"]
    .value_counts()
    .head(10)
    .to_dict()
)

# 3. Borough-wise complaints
borough_requests = (
    df["borough"]
    .value_counts()
    .to_dict()
)

# 4. Status distribution
status_distribution = (
    df["status"]
    .value_counts()
    .to_dict()
)

# 5. Agency-wise requests
agency_requests = (
    df["agency_name"]
    .value_counts()
    .head(10)
    .to_dict()
)

# 6. Monthly request trends
monthly_requests = (
    df.dropna(subset=["created_date"])
    .assign(month=lambda x: x["created_date"].dt.to_period("M").astype(str))
    ["month"]
    .value_counts()
    .sort_index()
    .to_dict()
)

# Prepare analytics report
analytics = {
    "total_requests": int(total_requests),
    "top_10_complaint_types": complaint_types,
    "borough_distribution": borough_requests,
    "status_distribution": status_distribution,
    "top_10_agencies": agency_requests,
    "monthly_request_trends": monthly_requests
}

# Save analytics report
output_path = Path("reports/analytics_report.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(analytics, file, indent=4)

print("\n========== CIVICLENS ANALYTICS ==========")
print("Total Requests:", total_requests)
print("\nTop Complaint Types:")
print(pd.Series(complaint_types))

print("\nBorough Distribution:")
print(pd.Series(borough_requests))

print("\nStatus Distribution:")
print(pd.Series(status_distribution))

print("\nAnalytics report saved:", output_path)