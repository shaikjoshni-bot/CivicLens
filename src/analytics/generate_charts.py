
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/processed/311_service_requests_cleaned.csv")
CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Chart 1: Top 10 complaint categories
top_complaints = df["complaint_type"].fillna("Unspecified").value_counts().head(10)

plt.figure(figsize=(11, 6))
top_complaints.sort_values().plot(kind="barh")
plt.title("Top 10 NYC 311 Complaint Categories")
plt.xlabel("Number of Requests")
plt.ylabel("Complaint Category")
plt.tight_layout()
plt.savefig(CHART_DIR / "top_10_complaints.png", dpi=150)
plt.close()

# Chart 2: Requests by borough
boroughs = df["borough"].fillna("UNSPECIFIED").value_counts()

plt.figure(figsize=(9, 6))
boroughs.plot(kind="bar")
plt.title("NYC 311 Service Requests by Borough")
plt.xlabel("Borough")
plt.ylabel("Number of Requests")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(CHART_DIR / "borough_distribution.png", dpi=150)
plt.close()

# Chart 3: Request status distribution
statuses = df["status"].fillna("UNSPECIFIED").value_counts()

plt.figure(figsize=(8, 8))
statuses.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("NYC 311 Request Status Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(CHART_DIR / "status_distribution.png", dpi=150)
plt.close()

print("All three analytics charts generated successfully.")

for chart in sorted(CHART_DIR.glob("*.png")):
    print(chart)
