import pandas as pd
from pathlib import Path

# Load raw dataset
df = pd.read_csv("data/raw/311_service_requests.csv")

# Create data dictionary
descriptions = {
    "unique_key": "Unique identifier for each service request",
    "created_date": "Date and time when the complaint was created",
    "closed_date": "Date and time when the complaint was closed",
    "agency": "Code of the department handling the request",
    "agency_name": "Full name of the responsible department",
    "complaint_type": "Category of the reported complaint",
    "descriptor": "Detailed description of the complaint",
    "incident_zip": "ZIP code where the incident occurred",
    "city": "City associated with the complaint",
    "borough": "NYC borough where the incident occurred",
    "status": "Current status of the service request",
    "resolution_description": "Explanation of how the complaint was handled",
    "latitude": "Geographic latitude of the incident",
    "longitude": "Geographic longitude of the incident"
}

dictionary = pd.DataFrame({
    "column_name": df.columns,
    "data_type": [str(df[col].dtype) for col in df.columns],
    "description": [
        descriptions.get(col, "Description to be reviewed")
        for col in df.columns
    ]
})

# Save data dictionary
output_path = Path("docs/data_dictionary/data_dictionary.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

dictionary.to_csv(output_path, index=False)

print("Data dictionary created successfully!")
print("Total columns documented:", len(dictionary))
print("Saved to:", output_path)