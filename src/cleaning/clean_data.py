import pandas as pd
from pathlib import Path

# Load raw dataset
input_path = Path("data/raw/311_service_requests.csv")
df = pd.read_csv(input_path)

print("Original dataset shape:", df.shape)

# 1. Remove duplicate service requests
df = df.drop_duplicates(subset=["unique_key"])

# 2. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# 3. Clean text columns
text_columns = df.select_dtypes(include=["object"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# 4. Convert date columns
date_columns = [
    "created_date",
    "closed_date",
    "due_date",
    "resolution_action_updated_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# 5. Standardize borough names
if "borough" in df.columns:
    df["borough"] = df["borough"].str.upper()

# 6. Save cleaned dataset
output_path = Path("data/processed/311_service_requests_cleaned.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\nCleaning completed!")
print("Cleaned dataset shape:", df.shape)
print("Saved to:", output_path)
print("Remaining duplicate keys:", df["unique_key"].duplicated().sum())