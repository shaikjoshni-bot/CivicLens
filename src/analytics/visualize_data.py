import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/311_service_requests_cleaned.csv")

# Create charts folder
output_dir = Path("charts")
output_dir.mkdir(parents=True, exist_ok=True)

# 1. Top 10 complaint types
top_complaints = df["complaint_type"].value_counts().head(10)

plt.figure(figsize=(12, 6))
top_complaints.plot(kind="bar")
plt.title("Top 10 NYC 311 Complaint Types")
plt.xlabel("Complaint Type")
plt.ylabel("Number of Requests")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(output_dir / "top_complaints.png")
plt.close()

# 2. Borough-wise requests
borough_counts = df["borough"].value_counts()

plt.figure(figsize=(8, 6))
borough_counts.plot(kind="bar")
plt.title("NYC 311 Requests by Borough")
plt.xlabel("Borough")
plt.ylabel("Number of Requests")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output_dir / "borough_distribution.png")
plt.close()

# 3. Complaint status distribution
status_counts = df["status"].value_counts()

plt.figure(figsize=(8, 6))
status_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("NYC 311 Complaint Status Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(output_dir / "status_distribution.png")
plt.close()

print("Visualizations created successfully!")

for file in output_dir.glob("*.png"):
    print("Saved:", file)