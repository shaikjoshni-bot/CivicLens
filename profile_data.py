import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/311_service_requests.csv")

print("\n========== DATASET OVERVIEW ==========")

# Dataset dimensions
print("\nShape:")
print(df.shape)

# Column names
print("\nColumns:")
print(df.columns.tolist())

# Data types
print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum().sort_values(ascending=False))

# Duplicate records
print("\nDuplicate Unique Keys:")
print(df["unique_key"].duplicated().sum())

# Complaint types
print("\nTop 10 Complaint Types:")
print(df["complaint_type"].value_counts().head(10))

# Borough distribution
print("\nBorough Distribution:")
print(df["borough"].value_counts())

# Complaint status
print("\nComplaint Status:")
print(df["status"].value_counts())

# Date range
df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")

print("\nDate Range:")
print("Earliest:", df["created_date"].min())
print("Latest:", df["created_date"].max())