import requests

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.csv"

params = {
    "$limit": 10000,
    "$order": "created_date DESC"
}

response = requests.get(url, params=params, timeout=120)

print("Status:", response.status_code)

if response.status_code == 200:
    rows = len(response.text.splitlines()) - 1
    print("Rows received:", rows)
    print("CSV preview:")
    print(response.text[:500])
else:
    print("API Error:", response.text)