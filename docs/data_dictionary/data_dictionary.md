# CivicLens - Data Dictionary

## Dataset Information

- Dataset: NYC 311 Service Requests
- Source: NYC Open Data
- Sample size: 10,000 records in the original extract
- File: data/processed/311_service_requests_cleaned.csv

## Column Definitions

| Column Name | Data Type | Description |
|---|---|---|
| unique_key | int64 | Unique identifier for the service request. |
| created_date | str | Date and time when the request was created. |
| closed_date | float64 | Date and time when the request was closed. |
| agency | str | Agency responsible for the request. |
| agency_name | str | Full name of the responsible agency. |
| complaint_type | str | Category of the reported complaint. |
| descriptor | str | Additional description of the complaint. |
| descriptor_2 | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| location_type | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| incident_zip | float64 | ZIP code associated with the incident. |
| incident_address | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| street_name | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| cross_street_1 | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| cross_street_2 | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| intersection_street_1 | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| intersection_street_2 | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| address_type | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| city | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| landmark | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| facility_type | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| status | str | Current status of the service request. |
| due_date | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| resolution_description | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| resolution_action_updated_date | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| community_board | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| council_district | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| police_precinct | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| bbl | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| borough | str | NYC borough associated with the request. |
| x_coordinate_state_plane | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| y_coordinate_state_plane | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| open_data_channel_type | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| park_facility_name | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| park_borough | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| vehicle_type | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| taxi_company_borough | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| taxi_pick_up_location | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| bridge_highway_name | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| bridge_highway_direction | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| road_ramp | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| bridge_highway_segment | float64 | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
| latitude | float64 | Latitude coordinate of the incident. |
| longitude | float64 | Longitude coordinate of the incident. |
| location | str | Field from the NYC 311 service request dataset. Refer to the official source for its detailed definition. |
