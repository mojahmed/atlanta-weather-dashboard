# Final Project - Create additional tables for database joins
# This makes extra tables so i can practice SQL JOIN operations

import pandas as pd
import random

print("Creating additional tables for database practice")

# Read the main weather data to get dates
try:
    existing_data = pd.read_csv("data/atlanta_air_quality.csv")
    dates = existing_data["Date"].tolist()
    print(f"Found {len(dates)} dates in weather data")
except:
    print("No existing data found, using sample dates")
    dates = ["2025-10-10", "2025-10-11", "2025-10-12", "2025-10-13", "2025-10-14", "2025-10-15"]

# createing weather alerts table (join)
alert_types = ["None", "Heat Advisory", "None", "Thunderstorm Watch", "None", "None"]
alerts_data = []

for i, date in enumerate(dates):
    alerts_data.append({
        "Date": date,
        "AlertType": alert_types[i % len(alert_types)],
        "Severity": "Moderate" if alert_types[i % len(alert_types)] != "None" else "None"
    })

alerts_df = pd.DataFrame(alerts_data)
alerts_df.to_csv("data/weather_alerts.csv", index=False)
print("Created weather_alerts.csv ")

# Create city info table
city_data = {
    "City": ["Atlanta"],
    "State": ["Georgia"], 
    "Country": ["USA"]
}
city_df = pd.DataFrame(city_data)
city_df.to_csv("data/city_info.csv", index=False)
print("Created city_info.csv")

print("All additional tables created! Ready for database imports.")