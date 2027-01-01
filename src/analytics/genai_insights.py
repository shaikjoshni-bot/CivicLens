
import pandas as pd
import json
import os

# Dataset location
DATA_PATH = "data/processed/311_service_requests_cleaned.csv"

# Analytics report location
OUTPUT_PATH = "reports/analytics_report.json"


# 1. Load cleaned dataset
def load_dataset():
    return pd.read_csv(DATA_PATH)


# 2. Calculate basic metrics
def calculate_basic_metrics(df):

    return {
        "total_requests": int(len(df)),
        "unique_complaint_types": int(
            df["complaint_type"].nunique()
        ),
        "unique_boroughs": int(
            df["borough"].nunique()
        )
    }


# 3. Calculate top complaint types
def calculate_top_complaints(df, top_n=10):

    complaint_counts = (
        df["complaint_type"]
        .dropna()
        .value_counts()
        .head(top_n)
    )

    return [
        {
            "complaint_type": str(complaint),
            "request_count": int(count)
        }
        for complaint, count in complaint_counts.items()
    ]


# 4. Calculate borough-wise distribution
def calculate_borough_distribution(df):

    borough_counts = (
        df["borough"]
        .dropna()
        .astype(str)
        .str.strip()
        .str.upper()
    )

    borough_counts = borough_counts[
        borough_counts != ""
    ].value_counts()

    total = int(borough_counts.sum())

    results = []

    for borough, count in borough_counts.items():

        percentage = (
            count / total * 100 if total else 0
        )

        results.append({
            "borough": str(borough),
            "request_count": int(count),
            "percentage": round(percentage, 2)
        })

    return results


# 5. Calculate monthly request trends
def calculate_monthly_trends(df):

    data = df.copy()

    data["created_date"] = pd.to_datetime(
        data["created_date"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["created_date"]
    )

    data["month"] = (
        data["created_date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_counts = (
        data.groupby("month")
        .size()
        .sort_index()
    )

    return [
        {
            "month": str(month),
            "request_count": int(count)
        }
        for month, count in monthly_counts.items()
    ]


# 6. Calculate request status distribution
def calculate_status_distribution(df):

    status_counts = (
        df["status"]
        .dropna()
        .astype(str)
        .str.strip()
        .str.upper()
        .value_counts()
    )

    return [
        {
            "status": str(status),
            "request_count": int(count)
        }
        for status, count in status_counts.items()
    ]


# 7. Generate complete analytics report
def generate_analytics_report(df):

    report = {
        "basic_metrics": calculate_basic_metrics(df),
        "top_complaints": calculate_top_complaints(df),
        "borough_distribution": calculate_borough_distribution(df),
        "monthly_trends": calculate_monthly_trends(df),
        "status_distribution": calculate_status_distribution(df)
    }

    return report


# 8. Save analytics report as JSON
def save_analytics_report(report):

    os.makedirs("reports", exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nAnalytics report saved: {OUTPUT_PATH}")


# 9. Display analytics report
def display_report(report):

    print("\n" + "=" * 50)
    print("          CIVICLENS DATA ANALYTICS")
    print("=" * 50)

    print("\n1. BASIC DATASET METRICS")

    for key, value in report["basic_metrics"].items():
        print(f"{key}: {value}")

    print("\n2. TOP 10 COMPLAINT TYPES")

    for item in report["top_complaints"]:
        print(
            f"{item['complaint_type']}: "
            f"{item['request_count']} requests"
        )

    print("\n3. BOROUGH-WISE DISTRIBUTION")

    for item in report["borough_distribution"]:
        print(
            f"{item['borough']}: "
            f"{item['request_count']} requests "
            f"({item['percentage']}%)"
        )

    print("\n4. MONTHLY REQUEST TRENDS")

    for item in report["monthly_trends"]:
        print(
            f"{item['month']}: "
            f"{item['request_count']} requests"
        )

    print("\n5. REQUEST STATUS DISTRIBUTION")

    for item in report["status_distribution"]:
        print(
            f"{item['status']}: "
            f"{item['request_count']} requests"
        )

    print("\n" + "=" * 50)
    print("          ANALYTICS COMPLETED")
    print("=" * 50)


# 10. Main program
if __name__ == "__main__":

    print("Loading CivicLens dataset...")

    df = load_dataset()

    report = generate_analytics_report(df)

    display_report(report)

    save_analytics_report(report)
