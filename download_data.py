
import requests
from pathlib import Path

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.csv"

params = {
    "$limit": 10000,
    "$order": "created_date DESC"
}

print("Downloading NYC 311 dataset...")

response = requests.get(url, params=params, timeout=120)
response.raise_for_status()

output_path = Path("data/raw/311_service_requests.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

output_path.write_bytes(response.content)

print("Download completed successfully!")
print("Saved to:", output_path)
print("File size:", round(output_path.stat().st_size / 1024, 2), "KB")
